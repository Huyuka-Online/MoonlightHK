$ErrorActionPreference = 'Stop'
$SourceRoot = Join-Path $PSScriptRoot 'upstream'
if (!(Test-Path (Join-Path $SourceRoot 'moonlight-qt.pro'))) { throw "Run Prepare-Source.ps1 first." }
if (!(Get-Command qmake.exe -ErrorAction SilentlyContinue)) { throw "Add the x64 MSVC Qt bin folder to PATH first." }
$Version = [System.IO.File]::ReadAllText((Join-Path $SourceRoot 'app\version.txt')).Trim()
if ($Version -notmatch '^(0|[1-9][0-9]{0,4})\.(0|[1-9][0-9]{0,4})\.(0|[1-9][0-9]{0,4})$') { throw "Invalid MoonlightHK version." }
$OrderingVersion = (& python (Join-Path $PSScriptRoot "release/version_policy.py") $Version --ordering-version).Trim()
if ($LASTEXITCODE -ne 0 -or $OrderingVersion -notmatch '^\d+\.\d+\.\d+\.\d+$') { throw "Invalid MoonlightHK version ordering." }
$env:CI_VERSION = $Version
if ($env:GITHUB_ENV) {
    "HK_VERSION=$Version" | Out-File -FilePath $env:GITHUB_ENV -Encoding utf8 -Append
}
$Deploy = Join-Path $SourceRoot 'build\deploy-x64-release'
$Dist = Join-Path $PSScriptRoot 'dist'
New-Item -ItemType Directory -Path $Dist -Force | Out-Null
Write-Host "Building MoonlightHK $Version"

Push-Location $SourceRoot
try {
    if (!(Test-Path 'libs\windows\lib\x64')) {
        & powershell -NoProfile -ExecutionPolicy Bypass -File .\setup-deps.ps1
        if ($LASTEXITCODE -ne 0) { throw "Dependency setup failed." }
    }
    & cmd.exe /d /c 'scripts\build-arch.bat Release x64'
    if ($LASTEXITCODE -ne 0) { throw "Compilation failed." }
    if (!(Test-Path (Join-Path $Deploy 'Moonlight.exe'))) { throw "Expected x64 executable missing." }
    New-Item -ItemType File -Path (Join-Path $Deploy 'portable.dat') -Force | Out-Null
    $Inactive = Join-Path $Deploy 'portable.dat.inactive'
    if (Test-Path $Inactive) { Remove-Item $Inactive -Force }
    Copy-Item (Join-Path $PSScriptRoot 'licenses') $Deploy -Recurse -Force
    Copy-Item (Join-Path $PSScriptRoot 'hk-core/licenses') (Join-Path $Deploy 'licenses/hk-rust') -Recurse -Force
    foreach ($Item in @('Run-Preview.cmd','LICENSE','SOURCE_INFO.txt','Build1.patch','README_KO.md','THIRD_PARTY_SOURCES.md','NOTICE.md','CHANGELOG.md')) {
        Copy-Item (Join-Path $PSScriptRoot $Item) $Deploy -Force
    }
}
finally { Pop-Location }

$PortableZip = Join-Path $Dist "MoonlightHK-$Version-Windows-x64-Portable.zip"
if (Test-Path $PortableZip) { throw "Output archive already exists; use a fresh dist folder." }
Push-Location $Deploy
try {
    & 7z.exe a -tzip $PortableZip '*'
    if ($LASTEXITCODE -ne 0) { throw "Portable archive failed." }
}
finally { Pop-Location }

# Inno Setup is provided by the Windows 2025 runner. Never download an unverified
# installer compiler from an arbitrary mirror.
$Compiler = Get-Command ISCC.exe -ErrorAction SilentlyContinue
if ($Compiler) { $Iscc = $Compiler.Source }
else {
    $Iscc = Join-Path ${env:ProgramFiles(x86)} 'Inno Setup 6\ISCC.exe'
    if (!(Test-Path $Iscc)) { throw "Install Inno Setup 6 before running this script." }
}
$Installer = Join-Path $Dist "MoonlightHK-$Version-Windows-x64-Setup.exe"
if (Test-Path $Installer) { throw "Installer output already exists." }
& $Iscc "/DAppVersion=$Version" "/DAppOrderingVersion=$OrderingVersion" "/DPayloadDir=$Deploy" "/DOutputPath=$Dist" (Join-Path $PSScriptRoot 'installer\MoonlightHK.iss')
if ($LASTEXITCODE -ne 0 -or !(Test-Path $Installer)) { throw "Installer compilation failed." }

$HashManifest = Join-Path $Dist 'SHA256SUMS.txt'
Get-ChildItem -LiteralPath $Dist -File | Where-Object Name -ne 'SHA256SUMS.txt' | Sort-Object Name | ForEach-Object {
    '{0}  {1}' -f (Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant(), $_.Name
} | Set-Content -LiteralPath $HashManifest -Encoding ascii
Write-Host "MoonlightHK $Version portable and installer ready: $Dist"
