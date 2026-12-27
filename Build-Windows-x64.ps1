$ErrorActionPreference = 'Stop'
$SourceRoot = Join-Path $PSScriptRoot 'upstream'
if (!(Test-Path (Join-Path $SourceRoot 'moonlight-qt.pro'))) { throw "Run Prepare-Source.ps1 first." }
if (!(Get-Command qmake.exe -ErrorAction SilentlyContinue)) { throw "Add the x64 MSVC Qt bin folder to PATH first." }
# The patched application title is the single source of truth for the preview number.
# Fail rather than produce an artifact with a stale or ambiguous label.
$TitlePath = Join-Path $SourceRoot 'app\gui\main.qml'
$TitleMatches = [regex]::Matches([System.IO.File]::ReadAllText($TitlePath), '(?m)^[ \t]*title:[ \t]*"Moonlight Apollo Preview - Build ([0-9]+(?:\.[0-9]+)*)"[ \t]*\r?$')
if ($TitleMatches.Count -ne 1) { throw "Expected exactly one versioned Moonlight Apollo Preview title in main.qml." }
$BuildNumber = $TitleMatches[0].Groups[1].Value
$UpstreamVersion = [System.IO.File]::ReadAllText((Join-Path $SourceRoot 'app\version.txt')).Trim()
if ($UpstreamVersion -notmatch '^[0-9]+(?:\.[0-9]+)+$') { throw "Invalid upstream version." }
$env:CI_VERSION = "$UpstreamVersion-build$BuildNumber"
if ($env:GITHUB_ENV) {
    "PREVIEW_BUILD_NUMBER=$BuildNumber" | Out-File -FilePath $env:GITHUB_ENV -Encoding utf8 -Append
}
Write-Host "Building MoonlightHK Build $BuildNumber ($env:CI_VERSION)"
$Deploy = Join-Path $SourceRoot 'build\deploy-x64-release'
Push-Location $SourceRoot
try {
    if (!(Test-Path 'libs\windows\lib\x64')) {
        & powershell -NoProfile -ExecutionPolicy Bypass -File .\setup-deps.ps1
        if ($LASTEXITCODE -ne 0) { throw "Dependency setup failed." }
    }
    # Match the upstream build script, but the patch skips the MSI entirely.
    & cmd.exe /d /c 'scripts\build-arch.bat Release x64'
    if ($LASTEXITCODE -ne 0) { throw "Compilation failed." }
    if (!(Test-Path (Join-Path $Deploy 'Moonlight.exe'))) { throw "Expected x64 executable missing." }
    New-Item -ItemType File -Path (Join-Path $Deploy 'portable.dat') -Force | Out-Null
    $Inactive = Join-Path $Deploy 'portable.dat.inactive'
    if (Test-Path $Inactive) { Remove-Item $Inactive -Force }
    Copy-Item (Join-Path $PSScriptRoot 'Run-Preview.cmd') $Deploy -Force
    Copy-Item (Join-Path $PSScriptRoot 'LICENSE') $Deploy -Force
    Copy-Item (Join-Path $PSScriptRoot 'SOURCE_INFO.txt') $Deploy -Force
    Copy-Item (Join-Path $PSScriptRoot 'Build1.patch') $Deploy -Force
    Copy-Item (Join-Path $PSScriptRoot 'README_KO.md') $Deploy -Force
    Write-Host "Portable Build $BuildNumber ready: $Deploy"
}
finally { Pop-Location }
