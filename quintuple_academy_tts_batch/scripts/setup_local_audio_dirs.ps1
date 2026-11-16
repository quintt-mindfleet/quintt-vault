# ==============================================================================
# Quintuple Academy — Local Audio Directory Setup Script (PowerShell)
# Creates canonical directory trees for Tier 1 sessions & common assets
# ==============================================================================

$BaseDir = "quintuple_academy_tts_batch\audio\approved"
Write-Host "Creating audio directory structure under: $BaseDir"

$Langs = @("en", "ta", "hi")

# 1. Common Reusable Assets
foreach ($lang in $Langs) {
    New-Item -ItemType Directory -Force -Path "$BaseDir\common\$lang" | Out-Null
}

# 2. Tier 1 Sessions (S01 through S10)
1..10 | ForEach-Object {
    $sessNum = "{0:D2}" -f $_
    $session = "WS-T1-S$sessNum"
    foreach ($lang in $Langs) {
        New-Item -ItemType Directory -Force -Path "$BaseDir\$session\$lang" | Out-Null
    }
}

Write-Host "All audio directories created successfully!" -ForegroundColor Green
Write-Host "Directory tree ready under: $BaseDir"
