$ErrorActionPreference = 'Stop'
$SourceRoot = Join-Path $PSScriptRoot 'upstream'
$Patch = Join-Path $PSScriptRoot 'Build1.patch'
$Expected = 'de2467e433821664cdd2224aad8c89a625be1ad9'
function Invoke-Git {
    & git @args
    if ($LASTEXITCODE -ne 0) { throw "git failed: $args" }
}
if (Test-Path $SourceRoot) { throw "upstream already exists. Use a fresh kit directory; no files were overwritten." }
Invoke-Git init $SourceRoot
Invoke-Git -C $SourceRoot config core.autocrlf false
Invoke-Git -C $SourceRoot remote add origin https://github.com/moonlight-stream/moonlight-qt.git
Invoke-Git -C $SourceRoot fetch --depth 1 origin $Expected
Invoke-Git -C $SourceRoot checkout --detach FETCH_HEAD
$Actual = (& git -C $SourceRoot rev-parse HEAD).Trim()
if ($LASTEXITCODE -ne 0 -or $Actual -ne $Expected) { throw "Wrong source revision: $Actual" }
Invoke-Git -C $SourceRoot submodule update --init --recursive
# Git for Windows may check out a binary Git patch with CRLF line endings.
# Normalize only CRLF to LF and write UTF-8 without a BOM before applying.
$NormalizedPatch = [System.IO.Path]::GetTempFileName()
try {
    $PatchText = [System.IO.File]::ReadAllText($Patch)
    $PatchText = $PatchText.Replace("`r`n", "`n")
    [System.IO.File]::WriteAllText($NormalizedPatch, $PatchText, [System.Text.UTF8Encoding]::new($false))
    Invoke-Git -C $SourceRoot apply --check --binary $NormalizedPatch
    Invoke-Git -C $SourceRoot apply --binary $NormalizedPatch
}
finally {
    Remove-Item -LiteralPath $NormalizedPatch -Force
}
& python (Join-Path $PSScriptRoot "hk-core/copy_source.py") (Join-Path $SourceRoot "hk-core")
if ($LASTEXITCODE -ne 0) { throw "Rust source preparation failed." }
Invoke-Git -C $SourceRoot diff --check
Write-Host "MoonlightHK source ready in $SourceRoot"

