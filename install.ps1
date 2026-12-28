# local-brain-kit installer for Windows (PowerShell 5.1+). ASCII only on purpose: PS 5.1 misreads UTF-8 without BOM.
# Usage: powershell -ExecutionPolicy Bypass -File install.ps1 -Notes "D:\Documents" [-Sync] [-SkipMcp] [-SkipSkills]
# Safe to run again: existing config.toml and existing skills are never overwritten.
param(
    [string]$Notes,
    [string]$ClaudeDir = (Join-Path $env:USERPROFILE '.claude'),
    [switch]$Sync,
    [switch]$SkipMcp,
    [switch]$SkipSkills
)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$env:PYTHONUTF8 = '1'
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Step($t) { Write-Host "`n== $t" -ForegroundColor Cyan }
function Need($cmd, $url) {
    if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "'$cmd' not found. Install it first: $url" }
}
function Run($what, [scriptblock]$block) {
    & $block
    if ($LASTEXITCODE -ne 0) { throw "$what failed (exit $LASTEXITCODE)" }
}

Step 'Checking prerequisites'
Need docker 'https://www.docker.com/products/docker-desktop/'
Need ollama 'https://ollama.com/download'
Need uv 'https://docs.astral.sh/uv/getting-started/installation/'
if (-not $SkipMcp) { Need claude 'https://claude.com/claude-code (or run again with -SkipMcp)' }

Step 'Configuration'
$config = Join-Path $root 'config.toml'
if (Test-Path -LiteralPath $config) {
    Write-Host 'config.toml already exists, keeping it'
} else {
    if (-not $Notes) { throw 'First install needs -Notes "<folder with your documents>"' }
    if (-not (Test-Path -LiteralPath $Notes -PathType Container)) { throw "Folder not found: $Notes" }
    $src = (Resolve-Path -LiteralPath $Notes).ProviderPath.Replace('\', '/')
    $text = [IO.File]::ReadAllText((Join-Path $root 'config.example.toml'), $utf8)
    $text = $text.Replace('sources = ["examples/sample-notes"]', "sources = [`"$src`"]")
    if ($env:SEEKDB_PORT) { $text = $text.Replace('port = 32881', "port = $($env:SEEKDB_PORT)") }
    [IO.File]::WriteAllText($config, $text, $utf8)
    Write-Host "documents folder: $src"
}

Step 'Starting the search database (Docker)'
Run 'docker compose' { docker compose --project-directory $root -f (Join-Path $root 'docker-compose.yml') up -d }

Step 'Downloading local AI models (about 3.3 GB the first time)'
$have = (ollama list) -join "`n"
if ($LASTEXITCODE -ne 0) { throw 'Ollama is not running. Start the Ollama app, then run install.ps1 again.' }
foreach ($m in 'embeddinggemma', 'qwen3.5:2b') {
    if ($have -match "(?m)^$([regex]::Escape($m))[:\s]") { Write-Host "$m already installed" }
    else { Run "ollama pull $m" { ollama pull $m } }
}

Step 'Installing Python packages'
Run 'uv sync' { uv sync --directory $root --no-dev --frozen }

Step 'Indexing your documents'
$ok = $false
foreach ($i in 1..12) {
    uv run --directory $root --no-dev --frozen python -m local_brain.cli ingest
    if ($LASTEXITCODE -eq 0) { $ok = $true; break }
    Write-Host "not ready yet, retry $i/12 in 5 s"
    Start-Sleep -Seconds 5
}
if (-not $ok) { throw 'Indexing failed. Check that Docker Desktop and Ollama are running, then run install.ps1 again.' }

if (-not $SkipSkills) {
    Step 'Installing AI skills'
    $dest = Join-Path $ClaudeDir 'skills'
    New-Item -ItemType Directory -Force $dest | Out-Null
    $added = 0; $kept = 0
    foreach ($s in [IO.File]::ReadAllLines((Join-Path $root 'starter\skills.txt'))) {
        if (-not $s.Trim()) { continue }
        $to = Join-Path $dest $s.Trim()
        if (Test-Path -LiteralPath $to) { $kept++; continue }
        Copy-Item -LiteralPath (Join-Path $root "skills\$($s.Trim())") -Destination $to -Recurse
        $added++
    }
    $fs = Join-Path $dest 'find-skill'
    if (Test-Path -LiteralPath $fs) { $kept++ } else {
        New-Item -ItemType Directory $fs | Out-Null
        $md = [IO.File]::ReadAllText((Join-Path $root 'starter\find-skill\SKILL.md'), $utf8)
        [IO.File]::WriteAllText((Join-Path $fs 'SKILL.md'), $md.Replace('__KIT__', $root.Replace('\', '/')), $utf8)
        $added++
    }
    Write-Host "skills added: $added, already there: $kept"
}

if (-not $SkipMcp) {
    Step 'Connecting to Claude Code (MCP)'
    # Call claude.exe / claude.cmd, not the claude.ps1 shim: the shim swallows '--'
    $claude = (Get-Command claude -CommandType Application | Select-Object -First 1).Source
    $ErrorActionPreference = 'Continue'
    & $claude mcp get local-brain *> $null
    $exists = ($LASTEXITCODE -eq 0)
    $ErrorActionPreference = 'Stop'
    if ($exists) { Write-Host 'MCP server local-brain already registered, keeping it' } else {
        Run 'claude mcp add' {
            & $claude mcp add local-brain --scope user -e PYTHONUTF8=1 -- uv run --directory $root --no-dev --frozen python -m local_brain.mcp_server
        }
    }
}

if ($Sync) {
    Step 'Scheduling automatic sync every 30 minutes'
    & (Join-Path $root 'scripts\install-sync-task.ps1') -Minutes 30
}

Step 'Done'
Write-Host 'Open the web page:  uv run --no-dev python -m local_brain.cli serve   then http://127.0.0.1:8765'
Write-Host 'In Claude Code try: /find-skill'
