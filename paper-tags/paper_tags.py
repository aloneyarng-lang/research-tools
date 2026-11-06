"""Generate Materia-compatible Markdown beside PDFs using the local tag registry."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
import unicodedata

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "标签词表.json"
DOI = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)
ABSTRACT = re.compile(
    r"(?ims)^[ \t]*(?:a\s*b\s*s\s*t\s*r\s*a\s*c\s*t\b|摘\s*要)[ \t:：—-]*"
    r"(.*?)(?=^[ \t]*(?:key\s*words?\b|关键词|(?:1[.\s]+)?introduction\b|引言)|\Z)"
)


def clean(value):
    return " ".join(str(value or "").split())


def normalized(value):
    value = re.sub(r"</?\s*(?:sub|sup)\s*>", "", clean(value), flags=re.I)
    return unicodedata.normalize("NFKC", value).translate(
        str.maketrans("–—−‐", "----")
    )


def load_registry(path=REGISTRY):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    categories = data["categories"]
    if set(categories) != {"期刊分区", "材料体系", "研究主题"}:
        raise ValueError("词表必须使用既定的三类标签。")
    if not 8 <= data["min_tags"] <= data["max_tags"] <= 15:
        raise ValueError("词表的单篇标签上下限必须在 8 至 15 个内。")
    known = set()
    for group, rules in categories.items():
        if not 1 <= rules["limit"] <= (1 if group == "期刊分区" else data["max_tags"]):
            raise ValueError(f"{group}的标签数量上限无效。")
        for tag in rules["tags"]:
            name = tag["name"]
            if not name.strip() or name in known or re.search(r"[,，;；\r\n]", name):
                raise ValueError(f"词表中的标签名无效或重复：{name}")
            known.add(name)
            tag["pattern"] = re.compile(tag["match"], re.I) if tag.get("match") else None
    return data


def evidence(text):
    abstract_match = ABSTRACT.search(text)
    abstract = clean(abstract_match.group(1))[:2400] if abstract_match else ""
    body = re.split(r"(?im)^\s*(?:\d+[.\s]+)?(?:references|bibliography|参考文献)\s*$",
                    text, maxsplit=1)[0][:60000]
    # Join line-broken words and chemical formulas before matching.
    body = re.sub(r"(?<=\w)[-\u00ad][ \t]*\r?\n[ \t]*(?=\w)", "", body)
    return abstract, body


def classify(registry, title, abstract="", zone="", old_tags=(), excluded=(), body=""):
    title, abstract, body = map(normalized, (title, abstract, body))
    old_tags, excluded = set(old_tags), set(excluded)
    candidates = []
    for group, rules in registry["categories"].items():
        for tag in rules["tags"]:
            name, pattern = tag["name"], tag["pattern"]
            if name in excluded:
                continue
            if group == "期刊分区":
                score = 100 if name == zone else 0
            else:
                title_hit = bool(pattern and pattern.search(title))
                abstract_hit = bool(pattern and pattern.search(abstract))
                hits = 0
                if pattern and body:
                    for _ in pattern.finditer(body):
                        hits += 1
                        if hits == 4:
                            break
                historical = name in old_tags or old_tags.intersection(tag.get("aliases", []))
                score = 16 * title_hit + 8 * abstract_hit + 5 * bool(historical and not tag.get("fallback"))
                score += (0, 1, 3, 4, 5)[hits]
                if tag.get("fallback"):
                    score = max(0, score - (10 if name in {"软磁材料", "磁性能"} else 2))
                if group == "材料体系" and not (title_hit or abstract_hit or historical):
                    score = min(score, 3)
            if score:
                candidates.append((score, group, tag))
    candidates.sort(key=lambda row: -row[0])
    active = [
        (score, group, tag) for score, group, tag in candidates
        if not any(
            other_score >= score - 2 and tag["name"] in other.get("covers", [])
            for other_score, _, other in candidates
        )
    ]
    selected = []
    used = {group: 0 for group in registry["categories"]}
    for score, group, tag in active:
        if used[group] >= registry["categories"][group]["limit"]:
            continue
        if tag.get("tier") == "chemistry" and tag.get("fallback") and any(
            other.get("tier") == "chemistry" and not other.get("fallback") and other_score >= score - 2
            for other_score, _, other in active
        ):
            continue
        if tag["name"] in {"软磁材料", "磁性能"} and len(selected) >= registry["min_tags"]:
            continue
        if len(selected) >= registry["min_tags"] and (
            score < 5 or (score < 8 and len(selected) >= 11)
        ):
            break
        selected.append((group, tag["name"]))
        used[group] += 1
        if len(selected) == registry["max_tags"]:
            break
    order = list(registry["categories"])
    selected.sort(key=lambda row: order.index(row[0]))
    return [name for _, name in selected]


def valid_tags(registry, tags):
    if not isinstance(tags, list) or any(not isinstance(tag, str) for tag in tags):
        raise ValueError("tags 必须是词表中标签组成的 JSON 数组。")
    if not registry["min_tags"] <= len(tags) <= registry["max_tags"] or len(set(tags)) != len(tags):
        raise ValueError("每篇需要 8–15 个不同的标签。")
    recognized = set()
    for group, rules in registry["categories"].items():
        names = {tag["name"] for tag in rules["tags"]}
        recognized.update(names)
        if len(names.intersection(tags)) > rules["limit"]:
            raise ValueError(f"{group}标签超过该类上限。")
    unknown = set(tags) - recognized
    if unknown:
        raise ValueError(f"标签尚未登记：{'、'.join(sorted(unknown))}")
    return tags


def pdf_command(program, *args):
    return subprocess.run(
        [program, *map(str, args)], capture_output=True, check=True,
        encoding="utf-8", errors="replace", timeout=45
    ).stdout


def extract(pdf, pdftotext, pdfinfo):
    text = pdf_command(pdftotext, "-f", 1, "-l", 10, "-enc", "UTF-8", pdf, "-")
    title = ""
    if pdfinfo:
        try:
            info = pdf_command(pdfinfo, "-enc", "UTF-8", pdf)
        except (OSError, subprocess.SubprocessError):
            info = ""
        match = re.search(r"^Title:\s*([^\r\n]+)", info, re.M)
        if match:
            candidate = clean(match.group(1))
            if not re.search(r"(?i)^(?:untitled|microsoft word|manuscript|https?://|PII:)|\.docx?$", candidate):
                title = candidate
    abstract, body = evidence(text)
    match = ABSTRACT.search(text)
    first_page = text.split("\f", 1)[0]
    labelled = re.search(r"(?:doi\s*:\s*|https?://(?:dx\.)?doi\.org/)(" + DOI.pattern + ")",
                         first_page, re.I)
    doi = DOI.search(labelled.group(1)) if labelled else DOI.search(
        first_page[:match.start() if match else 2500]
    )
    return title, abstract, body, (doi.group(0).rstrip(".,;") if doi else "")


def markdown(pdf, fields, tags, ready):
    section = "## 文献 1" if ready else "## 待复核"
    lines = ["# Materia 文献元数据", "", "格式版本: 2", "", section, ""]
    fields = {"文件名": pdf.name, **fields, "标签": "，".join(tags)}
    lines.extend(f"- {name}: {clean(value)}" for name, value in fields.items())
    if not ready:
        lines.extend(["", f"当前只找到 {len(tags)} 个有依据的标签。核对原文并补齐至 8–15 个后，"
                      "将本节标题改为“## 文献 1”，即可导入 Materia。"])
    return "\n".join(lines) + "\n"


def generate(pdf, registry, pdftotext, pdfinfo):
    override = pdf.with_suffix(".pdf.json")
    metadata = json.loads(override.read_text(encoding="utf-8-sig")) if override.is_file() else {}
    if not isinstance(metadata, dict):
        raise ValueError("元数据补充文件必须是 JSON 对象。")
    zone = metadata.get("zone", "")
    zones = {tag["name"] for tag in registry["categories"]["期刊分区"]["tags"]}
    if zone and zone not in zones:
        raise ValueError("zone 必须是词表中的中科院分区。")
    explicit = metadata.get("tags")
    if "tags" in metadata and not isinstance(explicit, list):
        raise ValueError("tags 必须是词表中标签组成的 JSON 数组。")
    if zone and explicit is not None and any(tag in zones - {zone} for tag in explicit if isinstance(tag, str)):
        raise ValueError("zone 和 tags 中的期刊分区不一致。")
    fingerprint = pdf.stat()
    extracted, abstract, body, doi = extract(pdf, pdftotext, pdfinfo)
    filename = re.match(r"^.+?\s+-\s+((?:19|20)\d{2})\s+-\s+(.+)$", pdf.stem)
    filename_title = filename.group(2) if filename else pdf.stem
    title = clean(metadata.get("title")) or extracted or filename_title
    classifier_title = title if title == filename_title or metadata.get("title") else f"{title} {filename_title}"
    tags = classify(registry, classifier_title, metadata.get("abstract") or abstract, zone, body=body)
    if explicit is not None:
        tags = valid_tags(registry, ([zone] if zone and zone not in explicit else []) + explicit)
    fields = {
        "标题": title, "发表年份": metadata.get("year") or (filename.group(1) if filename else ""), "期刊": metadata.get("journal"),
        "DOI": metadata.get("doi") or doi,
    }
    ready = len(tags) >= registry["min_tags"]
    content = markdown(pdf, fields, tags, ready)
    latest = pdf.stat()
    if (fingerprint.st_size, fingerprint.st_mtime_ns) != (latest.st_size, latest.st_mtime_ns):
        raise ValueError("PDF 正在写入，请在复制结束后重试。")
    output = pdf.with_suffix(".md")
    # The temporary file is ready before publication. A concurrent writer wins safely.
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=pdf.parent,
                                     prefix=".paper-tags-", suffix=".tmp", delete=False) as stream:
        temporary = Path(stream.name)
        stream.write(content)
    try:
        try:
            if os.name == "nt":
                temporary.rename(output)
            else:
                output.hardlink_to(temporary)
        except FileExistsError:
            return False
    finally:
        temporary.unlink(missing_ok=True)
    return True


def run(folder, watch, interval):
    folder.mkdir(parents=True, exist_ok=True)
    pdftotext = shutil.which("pdftotext")
    if not pdftotext:
        raise SystemExit("找不到 pdftotext。请先安装 Poppler，并将其加入 PATH。")
    pdfinfo = shutil.which("pdfinfo")
    previous, failed = {}, {}
    registry_signature = None
    while True:
        current = {}
        failures = 0
        signature = REGISTRY.stat().st_mtime_ns
        if signature != registry_signature:
            registry = load_registry()
            registry_signature = signature
        for pdf in sorted(folder.rglob("*")):
            if not pdf.is_file() or pdf.suffix.lower() != ".pdf" or pdf.with_suffix(".md").exists():
                continue
            try:
                stat = pdf.stat()
            except FileNotFoundError:
                continue
            override = pdf.with_suffix(".pdf.json")
            try:
                override_mtime = override.stat().st_mtime_ns
            except FileNotFoundError:
                override_mtime = None
            key = (stat.st_size, stat.st_mtime_ns, override_mtime, registry_signature)
            current[pdf] = key
            if watch and (previous.get(pdf) != key or failed.get(pdf) == key):
                continue
            try:
                if generate(pdf, registry, pdftotext, pdfinfo):
                    print(f"已生成 {pdf.with_suffix('.md').relative_to(folder)}", flush=True)
            except (OSError, ValueError, TypeError, subprocess.SubprocessError) as error:
                print(f"需检查 {pdf.relative_to(folder)}：{error}", flush=True)
                failed[pdf] = key
                failures += 1
        if not watch:
            return int(bool(failures))
        previous = current
        failed = {pdf: key for pdf, key in failed.items() if current.get(pdf) == key}
        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--papers", type=Path, default=ROOT / "papers", help="要扫描的 PDF 目录")
    parser.add_argument("--watch", action="store_true", help="持续监视，按 Ctrl+C 停止")
    args = parser.parse_args()
    if args.watch:
        print(f"正在监视 {args.papers.resolve()}，按 Ctrl+C 停止。", flush=True)
    try:
        return run(args.papers.resolve(), args.watch, interval=2)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
