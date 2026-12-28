# SPDX-License-Identifier: GPL-3.0-only
# Run on the maintainer's own Windows PC. NEVER commit the key or password.
[CmdletBinding()]
param(
    [string]$KeyDirectory = (Join-Path $env:LOCALAPPDATA "MoonlightHK-Signing")
)
$ErrorActionPreference = 'Stop'
$repo = 'Huyuka-Online/MoonlightHK'
$alias = 'moonlighthk'
Get-Command gh,keytool -ErrorAction Stop | Out-Null
function Invoke-Checked([string]$App, [string[]]$Arguments) {
    & $App @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$App $($Arguments -join ' ') failed (exit code $LASTEXITCODE)." }
}
Write-Host "Checking GitHub CLI authentication..."
Invoke-Checked gh @('auth','status','--hostname','github.com')
New-Item -ItemType Directory -Force -Path $KeyDirectory | Out-Null
$keystore = Join-Path $KeyDirectory "MoonlightHK.p12"
# Refuse to replace an already established certificate without matching backup.
# Parse JSON in PowerShell rather than passing quote-sensitive jq expressions
# through Windows PowerShell 5.1's legacy native argument quoting.
Write-Host "Checking existing repository signing secrets..."
$secretJson = (Invoke-Checked gh @('secret','list','--repo',$repo,'--json','name')) -join "`n"
$secretList = @($secretJson | ConvertFrom-Json | ForEach-Object { $_.name })
Write-Host "Checking the pinned signing certificate..."
$variableJson = (Invoke-Checked gh @('variable','list','--repo',$repo,'--json','name,value')) -join "`n"
$variableList = @($variableJson | ConvertFrom-Json | Where-Object { $_.name -eq 'HK_ANDROID_CERT_SHA256' } | ForEach-Object { $_.value })
if (!(Test-Path -LiteralPath $keystore) -and
    (($secretList -contains 'HK_ANDROID_KEYSTORE_B64') -or $variableList.Count -gt 0)) {
    throw 'Signing configuration already exists. Restore the original keystore instead of generating a new certificate.'
}
$password = Read-Host "Enter a strong keystore password (remember and back it up securely)" -AsSecureString
$ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($password)
try {
    $env:HK_SIGN_PASSWORD = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)
    if ($env:HK_SIGN_PASSWORD.Length -lt 12) { throw 'Use at least 12 characters.' }
    if (!(Test-Path -LiteralPath $keystore)) {
        Invoke-Checked keytool @('-genkeypair','-noprompt','-storetype','PKCS12','-keystore',$keystore,
            '-storepass:env','HK_SIGN_PASSWORD','-keypass:env','HK_SIGN_PASSWORD',
            '-alias',$alias,'-keyalg','RSA','-keysize','3072','-validity','10000','-dname','CN=MoonlightHK')
    }
    $cert = Join-Path $KeyDirectory "MoonlightHK-public.cer"
    Invoke-Checked keytool @('-exportcert','-storetype','PKCS12','-keystore',$keystore,
        '-storepass:env','HK_SIGN_PASSWORD','-alias',$alias,'-file',$cert)
    $fingerprint = (Get-FileHash -Algorithm SHA256 -LiteralPath $cert).Hash.ToLowerInvariant()
    if ($variableList.Count -gt 0 -and ($variableList.Count -ne 1 -or $variableList[0].ToLowerInvariant() -ne $fingerprint)) {
        throw 'Certificate differs from the pinned project certificate. No secrets changed.'
    }
    Write-Host "Public signing certificate SHA-256: $fingerprint"
    Write-Host "Keystore: $keystore"
    Write-Host "Keep an offline backup of this file AND its password. Never share either."
    $confirm = Read-Host "Type YES to configure the GitHub repository signing secrets"
    if ($confirm -cne 'YES') { throw 'Stopped before repository changes.' }
    [Convert]::ToBase64String([IO.File]::ReadAllBytes($keystore)) | & gh secret set HK_ANDROID_KEYSTORE_B64 --repo $repo
    if ($LASTEXITCODE -ne 0) { throw 'Failed to set keystore secret.' }
    $env:HK_SIGN_PASSWORD | & gh secret set HK_ANDROID_KEYSTORE_PASSWORD --repo $repo
    if ($LASTEXITCODE -ne 0) { throw 'Failed to set password secret.' }
    Invoke-Checked gh @('variable','set','HK_ANDROID_CERT_SHA256','--repo',$repo,'--body',$fingerprint)
    Write-Host "Signing secrets configured. Keep the private backup safe."
} finally {
    Remove-Item Env:HK_SIGN_PASSWORD -ErrorAction SilentlyContinue
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr)
}
