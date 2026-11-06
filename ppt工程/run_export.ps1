$pptxPath = Resolve-Path "output/周一汇报_反重力派单/08_周一最终10页精简主汇报/MON-PPT-08_周一最终10页精简主汇报.pptx"
$pdfPath = [System.IO.Path]::ChangeExtension($pptxPath.Path, ".pdf")
$outDir = "C:\Users\alone\OneDrive\Desktop\tools\ppt工程\output\周一汇报_反重力派单\08_周一最终10页精简主汇报\preview_slides"

$pptApp = New-Object -ComObject PowerPoint.Application
$pres = $pptApp.Presentations.Open($pptxPath.Path, -1, 0, 0)
$pres.SaveAs($pdfPath, 32)

$idx = 1
foreach ($slide in $pres.Slides) {
    $slideFile = Join-Path $outDir ("slide_{0:D2}.png" -f $idx)
    $slide.Export($slideFile, "PNG", 1920, 1080)
    $idx++
}

$pres.Close()
$pptApp.Quit()
[System.GC]::Collect()
[System.GC]::WaitForPendingFinalizers()
Write-Host "Export finished successfully."
