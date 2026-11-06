import csv
import os

out_path = 'output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性/关键绘图数据.csv'

# Read audit issues
audit_map = {}
with open('input/fe-soft-magnetic-composition-research/01-codex-research/data/audit-issues.csv', 'r', encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        audit_map[row['record_id']] = f"{row['issue']}: {row['detail']}"

fields = [
    '所属图表分类',
    '记录编号',
    '对应国标/参考牌号',
    '牌号关联层级',
    '化学式/成分',
    '微观组织状态',
    '样品形态',
    '工艺与热处理条件',
    '饱和磁极化/感应强度_T',
    '原始饱和量定义',
    '矫顽力_Am',
    '磁导率数值',
    '磁导率定义类型',
    '磁导率测试频率_Hz',
    '磁导率测试磁场_Am',
    '铁损_50Hz_1.5T_Wkg',
    '铁损_50Hz_1.7T_Wkg',
    '高频损耗_100kHz_0.05T_kWm3',
    '来源文献标识',
    '文献精确出处定位',
    'DOI',
    '入图与审计状态',
    '科学可比性说明与审计评注'
]

rows_to_write = []

# 1. Fig 2
with open('input/fe-soft-magnetic-composition-research/01-codex-research/data/02-saturation-coercivity-plotted-data.csv', 'r', encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        rec_id = r.get('record_id', '')
        audit_note = audit_map.get(rec_id, '')
        notes = r.get('notes', '')
        combined_notes = f"{notes} | {audit_note}" if audit_note else notes
        rows_to_write.append({
            '所属图表分类': '图2_饱和磁化-矫顽力关系',
            '记录编号': rec_id,
            '对应国标/参考牌号': r.get('grade_index', ''),
            '牌号关联层级': r.get('grade_relation', ''),
            '化学式/成分': r.get('composition_original', ''),
            '微观组织状态': r.get('state', ''),
            '样品形态': r.get('shape', ''),
            '工艺与热处理条件': r.get('treatment', ''),
            '饱和磁极化/感应强度_T': r.get('saturation_T', ''),
            '原始饱和量定义': r.get('saturation_quantity_original', ''),
            '矫顽力_Am': r.get('Hc_Am', ''),
            '磁导率数值': r.get('mu_value', ''),
            '磁导率定义类型': r.get('mu_kind', ''),
            '磁导率测试频率_Hz': r.get('mu_frequency_Hz', ''),
            '磁导率测试磁场_Am': r.get('mu_field_Am', ''),
            '铁损_50Hz_1.5T_Wkg': r.get('loss_Wkg_50Hz_1p5T', ''),
            '铁损_50Hz_1.7T_Wkg': r.get('loss_Wkg_50Hz_1p7T', ''),
            '高频损耗_100kHz_0.05T_kWm3': r.get('loss_kWm3_100kHz_0p05T', ''),
            '来源文献标识': r.get('source_id', ''),
            '文献精确出处定位': r.get('source_locator', ''),
            'DOI': r.get('source_doi', ''),
            '入图与审计状态': '入选绘图' if r.get('eligible', '').lower() == 'true' else '未入选/仅参考',
            '科学可比性说明与审计评注': combined_notes
        })

# 2. Fig 4
with open('input/fe-soft-magnetic-composition-research/01-codex-research/data/04-permeability-plotted-data.csv', 'r', encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        rec_id = r.get('record_id', '')
        audit_note = audit_map.get(rec_id, '')
        notes = r.get('notes', '')
        combined_notes = f"{notes} | {audit_note}" if audit_note else notes
        rows_to_write.append({
            '所属图表分类': '图4_磁导率多子集',
            '记录编号': rec_id,
            '对应国标/参考牌号': r.get('grade_index', ''),
            '牌号关联层级': r.get('grade_relation', ''),
            '化学式/成分': r.get('composition_original', ''),
            '微观组织状态': r.get('state', ''),
            '样品形态': r.get('shape', ''),
            '工艺与热处理条件': r.get('treatment', ''),
            '饱和磁极化/感应强度_T': r.get('saturation_T', ''),
            '原始饱和量定义': r.get('saturation_quantity_original', ''),
            '矫顽力_Am': r.get('Hc_Am', ''),
            '磁导率数值': r.get('mu_value', ''),
            '磁导率定义类型': r.get('mu_kind', ''),
            '磁导率测试频率_Hz': r.get('mu_frequency_Hz', ''),
            '磁导率测试磁场_Am': r.get('mu_field_Am', ''),
            '铁损_50Hz_1.5T_Wkg': r.get('loss_Wkg_50Hz_1p5T', ''),
            '铁损_50Hz_1.7T_Wkg': r.get('loss_Wkg_50Hz_1p7T', ''),
            '高频损耗_100kHz_0.05T_kWm3': r.get('loss_kWm3_100kHz_0p05T', ''),
            '来源文献标识': r.get('source_id', ''),
            '文献精确出处定位': r.get('source_locator', ''),
            'DOI': r.get('source_doi', ''),
            '入图与审计状态': '入选绘图' if r.get('eligible', '').lower() == 'true' else '未入选/仅参考',
            '科学可比性说明与审计评注': combined_notes
        })

# 3. Fig 5
with open('input/fe-soft-magnetic-composition-research/01-codex-research/data/05-loss-common-conditions-plotted-data.csv', 'r', encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        rec_id = r.get('record_id', '')
        audit_note = audit_map.get(rec_id, '')
        notes = r.get('notes', '')
        combined_notes = f"{notes} | {audit_note}" if audit_note else notes
        rows_to_write.append({
            '所属图表分类': '图5_50Hz同工况铁损',
            '记录编号': rec_id,
            '对应国标/参考牌号': r.get('grade_index', ''),
            '牌号关联层级': r.get('grade_relation', ''),
            '化学式/成分': r.get('composition_original', ''),
            '微观组织状态': r.get('state', ''),
            '样品形态': r.get('shape', ''),
            '工艺与热处理条件': r.get('treatment', ''),
            '饱和磁极化/感应强度_T': r.get('saturation_T', ''),
            '原始饱和量定义': r.get('saturation_quantity_original', ''),
            '矫顽力_Am': r.get('Hc_Am', ''),
            '磁导率数值': r.get('mu_value', ''),
            '磁导率定义类型': r.get('mu_kind', ''),
            '磁导率测试频率_Hz': r.get('mu_frequency_Hz', ''),
            '磁导率测试磁场_Am': r.get('mu_field_Am', ''),
            '铁损_50Hz_1.5T_Wkg': r.get('loss_Wkg_50Hz_1p5T', ''),
            '铁损_50Hz_1.7T_Wkg': r.get('loss_Wkg_50Hz_1p7T', ''),
            '高频损耗_100kHz_0.05T_kWm3': r.get('loss_kWm3_100kHz_0p05T', ''),
            '来源文献标识': r.get('source_id', ''),
            '文献精确出处定位': r.get('source_locator', ''),
            'DOI': r.get('source_doi', ''),
            '入图与审计状态': '入选绘图' if r.get('eligible', '').lower() == 'true' else '未入选/仅参考',
            '科学可比性说明与审计评注': combined_notes
        })

# 4. Fig 6
with open('input/fe-soft-magnetic-composition-research/01-codex-research/data/06-pulse-treatment-plotted-data.csv', 'r', encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        rec_id = r.get('record_id', '')
        audit_note = audit_map.get(rec_id, '')
        notes = r.get('notes', '')
        combined_notes = f"{notes} | {audit_note}" if audit_note else notes
        rows_to_write.append({
            '所属图表分类': '图6_脉冲退火演变',
            '记录编号': rec_id,
            '对应国标/参考牌号': r.get('grade_index', ''),
            '牌号关联层级': r.get('grade_relation', ''),
            '化学式/成分': r.get('composition_original', ''),
            '微观组织状态': r.get('state', ''),
            '样品形态': r.get('shape', ''),
            '工艺与热处理条件': r.get('treatment', ''),
            '饱和磁极化/感应强度_T': r.get('saturation_T', ''),
            '原始饱和量定义': r.get('saturation_quantity_original', ''),
            '矫顽力_Am': r.get('Hc_Am', ''),
            '磁导率数值': r.get('mu_value', ''),
            '磁导率定义类型': r.get('mu_kind', ''),
            '磁导率测试频率_Hz': r.get('mu_frequency_Hz', ''),
            '磁导率测试磁场_Am': r.get('mu_field_Am', ''),
            '铁损_50Hz_1.5T_Wkg': r.get('loss_Wkg_50Hz_1p5T', ''),
            '铁损_50Hz_1.7T_Wkg': r.get('loss_Wkg_50Hz_1p7T', ''),
            '高频损耗_100kHz_0.05T_kWm3': r.get('loss_kWm3_100kHz_0p05T', ''),
            '来源文献标识': r.get('source_id', ''),
            '文献精确出处定位': r.get('source_locator', ''),
            'DOI': r.get('source_doi', ''),
            '入图与审计状态': '入选绘图' if r.get('eligible', '').lower() == 'true' else '未入选/仅参考',
            '科学可比性说明与审计评注': combined_notes
        })

# 5. Powder core extension
with open('input/fe-soft-magnetic-composition-research/01-codex-research/data/08-powder-appendix-plotted-data.csv', 'r', encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        rec_id = r.get('record_id', '')
        audit_note = audit_map.get(rec_id, '')
        notes = r.get('notes', '')
        combined_notes = f"{notes} | {audit_note}" if audit_note else notes
        rows_to_write.append({
            '所属图表分类': '扩展子集_高频金属磁粉芯损耗',
            '记录编号': rec_id,
            '对应国标/参考牌号': r.get('grade_index', ''),
            '牌号关联层级': r.get('grade_relation', ''),
            '化学式/成分': r.get('composition_original', ''),
            '微观组织状态': r.get('state', ''),
            '样品形态': r.get('shape', ''),
            '工艺与热处理条件': f"包覆={r.get('coating','')}, 压制={r.get('compaction_MPa','')}MPa",
            '饱和磁极化/感应强度_T': r.get('saturation_T', ''),
            '原始饱和量定义': r.get('saturation_quantity_original', ''),
            '矫顽力_Am': r.get('Hc_Am', ''),
            '磁导率数值': r.get('mu_value', ''),
            '磁导率定义类型': r.get('mu_kind', ''),
            '磁导率测试频率_Hz': r.get('mu_frequency_Hz', ''),
            '磁导率测试磁场_Am': r.get('mu_field_Am', ''),
            '铁损_50Hz_1.5T_Wkg': r.get('loss_Wkg_50Hz_1p5T', ''),
            '铁损_50Hz_1.7T_Wkg': r.get('loss_Wkg_50Hz_1p7T', ''),
            '高频损耗_100kHz_0.05T_kWm3': r.get('loss_kWm3_100kHz_0p05T', ''),
            '来源文献标识': r.get('source_id', ''),
            '文献精确出处定位': r.get('source_locator', ''),
            'DOI': r.get('source_doi', ''),
            '入图与审计状态': '扩展对比',
            '科学可比性说明与审计评注': combined_notes
        })

# 6. Standalone audit entries not in plotted data
plotted_rec_ids = {row['记录编号'] for row in rows_to_write}
with open('input/fe-soft-magnetic-composition-research/01-codex-research/data/audit-issues.csv', 'r', encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        rec_id = r.get('record_id', '')
        if rec_id not in plotted_rec_ids:
            rows_to_write.append({
                '所属图表分类': '审计专题_冲突剔除与口径校正',
                '记录编号': rec_id,
                '对应国标/参考牌号': '审计条目',
                '牌号关联层级': 'audit_item',
                '化学式/成分': '见评注',
                '微观组织状态': '见评注',
                '样品形态': '见评注',
                '工艺与热处理条件': '见评注',
                '饱和磁极化/感应强度_T': '',
                '原始饱和量定义': '',
                '矫顽力_Am': '',
                '磁导率数值': '',
                '磁导率定义类型': '',
                '磁导率测试频率_Hz': '',
                '磁导率测试磁场_Am': '',
                '铁损_50Hz_1.5T_Wkg': '',
                '铁损_50Hz_1.7T_Wkg': '',
                '高频损耗_100kHz_0.05T_kWm3': '',
                '来源文献标识': rec_id.split('-')[0] if '-' in rec_id else '',
                '文献精确出处定位': r.get('issue', ''),
                'DOI': '',
                '入图与审计状态': '严格剔除/修正说明',
                '科学可比性说明与审计评注': r.get('detail', '')
            })

with open(out_path, 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows_to_write)

print(f'Successfully wrote {len(rows_to_write)} rows to {out_path}')
