$ErrorActionPreference = "Stop"
if (-not (Get-Command node -ErrorAction SilentlyContinue))   { throw "Node.js 22+ required" }
$nodeMajor = [int](((node -v) -replace 'v', '') -split '\.')[0]
if ($nodeMajor -lt 22)                                       { throw "Node.js 22+ required (found v$nodeMajor)" }
if (-not (Get-Command npx -ErrorAction SilentlyContinue))    { throw "Node 22+ / npx required" }
$SkillDir = Join-Path $HOME ".claude/skills"
if (-not (Test-Path (Join-Path $SkillDir "seo-pl"))) { throw "seo-pl not installed" }
$SourceDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillTarget = Join-Path $SkillDir "seo-pl-unlighthouse"
New-Item -ItemType Directory -Path $SkillTarget -Force | Out-Null
$skillRaw = [System.IO.File]::ReadAllText((Join-Path $SourceDir "skills/seo-pl-unlighthouse/SKILL.md"))
$skillRewritten = $skillRaw.Replace('"${CLAUDE_PLUGIN_ROOT}/scripts/seo-pl"', '"$HOME/.claude/skills/seo-pl/scripts/seo-pl"')
[System.IO.File]::WriteAllText((Join-Path $SkillTarget "SKILL.md"), $skillRewritten, (New-Object System.Text.UTF8Encoding $false))
try {
    $ErrorActionPreference = "Continue"
    & npx --yes --package=unlighthouse@0.13.5 unlighthouse-ci --help *> $null
} finally {
    $ErrorActionPreference = "Stop"
}
Write-Host "Done."
