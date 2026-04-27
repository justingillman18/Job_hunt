$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root
$SystemPrompt = Get-Content -Raw -Path (Join-Path $Root "SYSTEM_PROMPT.md")
claude --append-system-prompt $SystemPrompt @args
