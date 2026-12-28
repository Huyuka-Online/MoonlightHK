# Read-only feasibility probe. A successful probe is not an x86 build.
param([Parameter(Mandatory=$true)][string]$QtRoot,
      [Parameter(Mandatory=$true)][string]$DependencyRoot)
$ErrorActionPreference = 'Stop'
$qmake = Join-Path $QtRoot 'bin\qmake.exe'
$qconfig = Join-Path $QtRoot 'mkspecs\qconfig.pri'
if (!(Test-Path $qmake) -or !(Test-Path $qconfig)) { throw 'A dedicated 32-bit Qt SDK is required.' }
$config = Get-Content $qconfig -Raw
if ($config -notmatch '(?m)^\s*QT_ARCH\s*=\s*i386\s*$') { throw 'Qt kit is not an i386/32-bit build.' }
$lib = Join-Path $DependencyRoot 'lib\x86'
$include = Join-Path $DependencyRoot 'include\x86'
if (!(Test-Path $lib) -or !(Test-Path $include)) { throw 'Dedicated x86 dependency libraries and headers are missing.' }
if (!(Get-Command cl.exe -ErrorAction SilentlyContinue) -or !(Get-Command dumpbin.exe -ErrorAction SilentlyContinue)) {
  throw 'Use the Visual Studio x86 Native Tools command prompt.'
}
$compiler = & cl.exe /? 2>&1 | Out-String
if ($compiler -notmatch '(?i)\b(x86|80x86)\b') { throw 'Compiler does not report x86 target.' }
$items = Get-ChildItem -LiteralPath $lib -Recurse -File -Include '*.lib','*.dll'
if ($items.Count -eq 0) { throw 'No x86 library files found.' }
foreach ($item in $items) {
  $headers = & dumpbin.exe /headers $item.FullName 2>&1 | Out-String
  if ($LASTEXITCODE -ne 0 -or $headers -notmatch '(?i)\b14C machine \(x86\)' -or $headers -match '(?i)(8664|AA64) machine') {
    throw "Non-x86 or unrecognized library: $($item.Name)"
  }
}
& $qmake -query QT_VERSION
Write-Host 'Feasibility prerequisites detected. x86 qmake/linker and decoder port still required; not a release build.'
