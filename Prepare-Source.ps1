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
Invoke-Git -C $SourceRoot apply --check --binary $Patch
Invoke-Git -C $SourceRoot apply --binary $Patch
Invoke-Git -C $SourceRoot diff --check
Write-Host "Build 1 source ready in $SourceRoot"
