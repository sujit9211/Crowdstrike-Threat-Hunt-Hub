# Publish the tracked Wiki/ source directory to the separate GitHub Wiki repo.
# Run from the project root:
# $env:WIKI_URL = "https://github.com/USERNAME/REPO.wiki.git"
# .\scripts\publish_wiki.ps1
$ErrorActionPreference = "Stop"

if (-not $env:WIKI_URL) {
    throw "Set WIKI_URL to your GitHub Wiki clone URL first."
}

$temp = Join-Path ([System.IO.Path]::GetTempPath()) ("thh-wiki-" + [guid]::NewGuid())
git clone $env:WIKI_URL $temp
if ($LASTEXITCODE -ne 0) { throw "Could not clone the Wiki repository." }

try {
    Copy-Item -Path (Join-Path (Get-Location) "Wiki\*") -Destination $temp -Recurse -Force
    Push-Location $temp
    git add .
    git diff --cached --quiet
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Wiki is already up to date."
    } else {
        git commit -m "Update project wiki"
        if ($LASTEXITCODE -ne 0) { throw "Commit failed." }
        git push
        if ($LASTEXITCODE -ne 0) { throw "Push failed." }
    }
    Pop-Location
}
finally {
    Remove-Item -Path $temp -Recurse -Force -ErrorAction SilentlyContinue
}
