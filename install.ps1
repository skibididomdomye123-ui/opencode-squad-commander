# Install squad-commander skill + agents into OpenCode.
# Usage:
#   .\install.ps1                     # project-local (.opencode here)
#   .\install.ps1 -Scope Global       # all projects (~/.config/opencode)
#   .\install.ps1 -Destination C:\path\to\.opencode
param(
    [ValidateSet("Project", "Global")]
    [string]$Scope = "Project",
    [string]$Destination
)

$ErrorActionPreference = "Stop"

if (-not $Destination) {
    if ($Scope -eq "Global") {
        $Destination = Join-Path $HOME ".config\opencode"
    } else {
        $Destination = Join-Path (Get-Location) ".opencode"
    }
}

$srcRoot = Join-Path $PSScriptRoot ".opencode"
foreach ($dir in @("skills", "agents", "commands")) {
    $src = Join-Path $srcRoot $dir
    $dst = Join-Path $Destination $dir
    New-Item -ItemType Directory -Force -Path $dst | Out-Null
    Copy-Item -Recurse -Force -Path (Join-Path $src "*") -Destination $dst
    Write-Host "installed $dir -> $dst"
}

Write-Host ""
Write-Host "Done. In OpenCode run /reload (or start a new session), then try:"
Write-Host "  /squad add a comments feature to this app"
Write-Host "Files with the same name in the destination were overwritten."
