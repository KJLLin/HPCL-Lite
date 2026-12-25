# HPCL Microsoft Store package builder (MSIX).
#
# Produces a Store-ready .msix from the shadow JAR:
#   1. jlink  -> trimmed runtime image that already contains JavaFX
#   2. jpackage -> app-image with a native HPCL.exe launcher (no Java install needed)
#   3. makeappx -> .msix package that Partner Center accepts directly
#
# The script is intentionally English-only so it behaves the same under
# Windows PowerShell 5.1 (which reads BOM-less files as ANSI) and PowerShell 7.
#
# Example:
#   .\store\make-msix.ps1 `
#     -JarPath HMCL\build\libs\HPCL-3.17.1.jar `
#     -Version 3.17.1.0 `
#     -IdentityName 12345KJLLin.HPCL `
#     -Publisher "CN=00000000-0000-0000-0000-000000000000" `
#     -PublisherDisplayName KJLLin

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$JarPath,
    [Parameter(Mandatory = $true)][string]$Version,
    [Parameter(Mandatory = $true)][string]$IdentityName,
    [Parameter(Mandatory = $true)][string]$Publisher,
    [string]$PublisherDisplayName = 'KJLLin',
    [string]$DisplayName = 'HPCL',
    [string]$Description = 'A lightweight launcher for Minecraft: Java Edition.',
    [ValidateSet('x64', 'arm64')][string]$Architecture = 'x64',
    [string]$OutputDir = 'build/store',
    [string]$RuntimeImage = '',
    [string]$JavaHome = $env:JAVA_HOME,
    [string]$CertificatePath = '',
    [string]$CertificatePassword = '',
    [switch]$KeepLayout
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$storeDir = Join-Path $repoRoot 'store'
$outputRoot = if ([System.IO.Path]::IsPathRooted($OutputDir)) { $OutputDir } else { Join-Path $repoRoot $OutputDir }
$layoutDir = Join-Path $outputRoot 'layout'
$appImageParent = Join-Path $outputRoot 'jpackage'
$manifestSource = Join-Path $storeDir 'AppxManifest.xml'
$iconSource = Join-Path $repoRoot 'config/launcher/HPCL.ico'
$logoSource = Join-Path $repoRoot 'config/launcher/hpcl-logo-512.png'

function Write-Step([string]$message) {
    Write-Host ''
    Write-Host "==> $message" -ForegroundColor Cyan
}

function Assert-File([string]$path, [string]$label) {
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        throw "$label not found: $path"
    }
}

function Get-JavaTool([string]$tool) {
    # Prefer JAVA_HOME so CI and local builds use the same JDK that carries JavaFX.
    if ($JavaHome) {
        $candidate = Join-Path $JavaHome "bin/$tool.exe"
        if (Test-Path -LiteralPath $candidate) { return $candidate }
    }
    $command = Get-Command $tool -ErrorAction SilentlyContinue
    if ($command) { return $command.Source }
    throw "Cannot find $tool. Set -JavaHome to a JDK 21 that bundles JavaFX (Zulu FX, Liberica Full)."
}

function Get-MakeAppx {
    # makeappx.exe ships with the Windows SDK; pick the newest installed version.
    $roots = @(
        "${env:ProgramFiles(x86)}\Windows Kits\10\bin",
        "$env:ProgramFiles\Windows Kits\10\bin"
    )
    foreach ($root in $roots) {
        if (-not (Test-Path -LiteralPath $root)) { continue }
        $candidates = Get-ChildItem -LiteralPath $root -Directory -ErrorAction SilentlyContinue |
            Where-Object { $_.Name -match '^\d+\.\d+\.\d+\.\d+$' } |
            Sort-Object { [version]$_.Name } -Descending
        foreach ($candidate in $candidates) {
            $exe = Join-Path $candidate.FullName 'x64/makeappx.exe'
            if (Test-Path -LiteralPath $exe) { return $exe }
        }
    }
    throw 'makeappx.exe not found. Install the Windows SDK (or run this on a windows-latest GitHub runner).'
}

function Get-SignTool {
    # signtool.exe ships with the Windows SDK but is never on PATH, not even on CI images.
    $roots = @(
        "${env:ProgramFiles(x86)}\Windows Kits\10\bin",
        "$env:ProgramFiles\Windows Kits\10\bin"
    )
    foreach ($root in $roots) {
        if (-not (Test-Path -LiteralPath $root)) { continue }
        $candidates = Get-ChildItem -LiteralPath $root -Directory -ErrorAction SilentlyContinue |
            Where-Object { $_.Name -match '^\d+\.\d+\.\d+\.\d+$' } |
            Sort-Object { [version]$_.Name } -Descending
        foreach ($candidate in $candidates) {
            foreach ($toolDir in @('x64', 'x86')) {
                $exe = Join-Path $candidate.FullName "$toolDir/signtool.exe"
                if (Test-Path -LiteralPath $exe) { return $exe }
            }
        }
    }
    throw 'signtool.exe not found. Install the Windows SDK (or run this on a windows-latest GitHub runner).'
}

if ($Version -notmatch '^\d+\.\d+\.\d+\.\d+$') {
    throw "Version must have four numeric parts for MSIX, for example 3.17.1.0 (got '$Version')."
}
if (-not $Publisher.StartsWith('CN=')) {
    throw "Publisher must be the full distinguished name from Partner Center, for example 'CN=xxxx' (got '$Publisher')."
}

Assert-File $JarPath 'Launcher JAR'
Assert-File $manifestSource 'AppxManifest.xml template'
Assert-File $iconSource 'Launcher icon'
Assert-File $logoSource 'Launcher logo'

Write-Step "Preparing output directories"
if (Test-Path -LiteralPath $layoutDir) { Remove-Item -LiteralPath $layoutDir -Recurse -Force }
New-Item -ItemType Directory -Path $layoutDir -Force | Out-Null
New-Item -ItemType Directory -Path $appImageParent -Force | Out-Null

$jlink = Get-JavaTool 'jlink'
$jpackage = Get-JavaTool 'jpackage'

# Module set required by HMCL/HPCL at runtime; JavaFX is present only in a
# JavaFX-enabled JDK, which is why the build must not use a plain OpenJDK.
$modules = @(
    'java.base', 'java.desktop', 'java.logging', 'java.management', 'java.naming',
    'java.net.http', 'java.prefs', 'java.scripting', 'java.sql', 'java.xml',
    'jdk.attach', 'jdk.charsets', 'jdk.crypto.ec', 'jdk.unsupported',
    'javafx.base', 'javafx.controls', 'javafx.graphics'
) -join ','

if (-not $RuntimeImage) {
    Write-Step "Building trimmed runtime image (jlink)"
    $RuntimeImage = Join-Path $outputRoot 'runtime'
    if (Test-Path -LiteralPath $RuntimeImage) { Remove-Item -LiteralPath $RuntimeImage -Recurse -Force }
    & $jlink `
        --add-modules $modules `
        --strip-debug --no-header-files --no-man-pages `
        --compress=2 `
        --output $RuntimeImage
    if ($LASTEXITCODE -ne 0) { throw "jlink failed with exit code $LASTEXITCODE" }
} else {
    Write-Step "Reusing runtime image at $RuntimeImage"
}

Write-Step "Creating native app-image (jpackage)"
$inputDir = Join-Path $outputRoot 'app-input'
if (Test-Path -LiteralPath $inputDir) { Remove-Item -LiteralPath $inputDir -Recurse -Force }
New-Item -ItemType Directory -Path $inputDir -Force | Out-Null
Copy-Item -LiteralPath $JarPath -Destination (Join-Path $inputDir 'HPCL.jar') -Force

# HMCL relies on deep reflection into JavaFX internals. A jar launched with
# `java -jar` reads Add-Opens from its manifest, but jpackage starts the app with
# `-cp`, so every package must be opened explicitly here.
$openPackages = @(
    'java.base/java.lang',
    'java.base/java.lang.reflect',
    'java.base/jdk.internal.loader',
    'javafx.base/com.sun.javafx.binding',
    'javafx.base/com.sun.javafx.event',
    'javafx.base/com.sun.javafx.runtime',
    'javafx.base/javafx.beans.property',
    'javafx.graphics/javafx.css',
    'javafx.graphics/javafx.stage',
    'javafx.graphics/javafx.scene',
    'javafx.graphics/com.sun.glass.ui',
    'javafx.graphics/com.sun.javafx.stage',
    'javafx.graphics/com.sun.javafx.util',
    'javafx.graphics/com.sun.prism',
    'javafx.controls/com.sun.javafx.scene.control',
    'javafx.controls/com.sun.javafx.scene.control.behavior',
    'javafx.graphics/com.sun.javafx.tk.quantum',
    'javafx.controls/javafx.scene.control.skin',
    'jdk.attach/sun.tools.attach'
)

$javaOptions = @(
    # JavaFX and jdk.attach live in the jlink runtime image, not on the classpath:
    # they must be resolved explicitly or the launcher dies with NoClassDefFoundError.
    '--add-modules=javafx.base,javafx.controls,javafx.graphics,jdk.attach',
    '--add-opens=java.base/java.lang=ALL-UNNAMED',
    '-Dhpcl.store=true',
    '-Dfile.encoding=UTF-8',
    '-Dsun.stdout.encoding=UTF-8',
    '-Dsun.stderr.encoding=UTF-8'
)
foreach ($package in $openPackages) {
    # HPCL imports com.sun.javafx.* directly (the bundled JFoenix sources), so the
    # packages must be exported as well as opened; --add-opens alone is not enough.
    $javaOptions += "--add-opens=$package=ALL-UNNAMED"
    $javaOptions += "--add-exports=$package=ALL-UNNAMED"
}

$jpackageArgs = @(
    '--type', 'app-image',
    '--name', 'HPCL',
    '--dest', $appImageParent,
    '--input', $inputDir,
    '--main-jar', 'HPCL.jar',
    '--main-class', 'org.jackhuang.hmcl.Main',
    '--runtime-image', $RuntimeImage,
    '--icon', $iconSource,
    '--app-version', ($Version -replace '\.\d+$', ''),
    '--vendor', $PublisherDisplayName,
    '--description', $Description
)
foreach ($option in $javaOptions) {
    $jpackageArgs += @('--java-options', $option)
}
& $jpackage @jpackageArgs
if ($LASTEXITCODE -ne 0) { throw "jpackage failed with exit code $LASTEXITCODE" }

$appImage = Join-Path $appImageParent 'HPCL'
if (-not (Test-Path -LiteralPath $appImage)) { throw "jpackage did not produce $appImage" }

Write-Step "Generating tile assets"
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) { $python = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $python) { throw 'Python is required to render tile assets (pip install pillow).' }
& $python.Source (Join-Path $storeDir 'make_assets.py') --logo $logoSource --logo-script (Join-Path $repoRoot 'config/launcher/gen_logo.py') --out (Join-Path $layoutDir 'Assets')
if ($LASTEXITCODE -ne 0) { throw "Asset generation failed with exit code $LASTEXITCODE" }

Write-Step "Assembling package layout"
$packageAppDir = Join-Path $layoutDir 'HPCL'
New-Item -ItemType Directory -Path $packageAppDir -Force | Out-Null
Copy-Item -Path (Join-Path $appImage '*') -Destination $packageAppDir -Recurse -Force

# GPLv3 requires the license text to travel with every distributed copy.
Copy-Item -LiteralPath (Join-Path $repoRoot 'LICENSE') -Destination (Join-Path $packageAppDir 'LICENSE.txt') -Force

Write-Step "Writing AppxManifest.xml"
$manifest = Get-Content -LiteralPath $manifestSource -Raw -Encoding UTF8
$manifest = $manifest.Replace('__IDENTITY_NAME__', $IdentityName)
$manifest = $manifest.Replace('__PUBLISHER__', $Publisher)
$manifest = $manifest.Replace('__PUBLISHER_DISPLAY_NAME__', $PublisherDisplayName)
$manifest = $manifest.Replace('__DISPLAY_NAME__', $DisplayName)
$manifest = $manifest.Replace('__DESCRIPTION__', $Description)
$manifest = $manifest.Replace('__VERSION__', $Version)
$manifest = $manifest.Replace('__ARCH__', $Architecture)
[System.IO.File]::WriteAllText((Join-Path $layoutDir 'AppxManifest.xml'), $manifest, (New-Object System.Text.UTF8Encoding($false)))

Write-Step "Packing MSIX"
$makeappx = Get-MakeAppx
$msixPath = Join-Path $outputRoot ("HPCL-$Version-$Architecture.msix")
if (Test-Path -LiteralPath $msixPath) { Remove-Item -LiteralPath $msixPath -Force }
& $makeappx pack /d $layoutDir /p $msixPath /o
if ($LASTEXITCODE -ne 0) { throw "makeappx failed with exit code $LASTEXITCODE" }

if ($CertificatePath) {
    Write-Step "Signing package for local testing"
    $signtool = Get-SignTool
    & $signtool sign /fd SHA256 /a /f $CertificatePath /p $CertificatePassword $msixPath
    if ($LASTEXITCODE -ne 0) { throw "signtool failed with exit code $LASTEXITCODE" }
}

if (-not $KeepLayout) {
    Remove-Item -LiteralPath $layoutDir -Recurse -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath $inputDir -Recurse -Force -ErrorAction SilentlyContinue
}

$sizeMb = [math]::Round((Get-Item -LiteralPath $msixPath).Length / 1MB, 1)
Write-Host ''
Write-Host "Package ready: $msixPath ($sizeMb MB)" -ForegroundColor Green
Write-Host 'Upload this file on Partner Center > your product > Packages.'