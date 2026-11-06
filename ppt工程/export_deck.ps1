param(
    [string]$pptxPath = "output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性/test.pptx",
    [string]$pdfPath = "output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性/test.pdf",
    [string]$previewDir = "output/周一汇报_反重力派单/03_各牌号定量性能与数据可比性/preview_slides"
)

$absPptx = (Resolve-Path $pptxPath).Path
$absPdf = [System.IO.Path]::GetFullPath($pdfPath)
$absPreviewDir = [System.IO.Path]::GetFullPath($previewDir)

if (-not (Test-Path $absPreviewDir)) {
    New-Item -ItemType Directory -Force -Path $absPreviewDir | Out-Null
}

$ppt = New-Object -ComObject PowerPoint.Application
try {
    $pres = $ppt.Presentations.Open($absPptx, [Microsoft.Office.Core.MsoTriState]::msoTrue, [Microsoft.Office.Core.MsoTriState]::msoFalse, [Microsoft.Office.Core.MsoTriState]::msoFalse)
    # Save as PDF (32 = ppSaveAsPDF)
    $pres.SaveAs($absPdf, 32)
    Write-Host "PDF exported to:" $absPdf

    # Export slides
    $i = 1
    foreach ($slide in $pres.Slides) {
        $slidePng = Join-Path $absPreviewDir ("slide_{0:D2}.png" -f $i)
        $slide.Export($slidePng, "PNG", 1920, 1080)
        Write-Host "Slide $i exported to:" $slidePng
        $i++
    }
    $pres.Close()
} finally {
    $ppt.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt) | Out-Null
}
