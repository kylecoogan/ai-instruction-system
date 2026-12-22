# Keep the local AI profiles on the latest SYSTEM_PROMPT.md and the Codex skills on GitHub main.
# Installs the skills plugin in Codex (once), then registers a scheduled task for the signed-in
# user that runs sync_profiles.py update at sign-in and every 5 minutes, without a console window.
# Claude gets the skills from the plugin on your claude.ai account, which syncs to Claude Code.
#   Install:    powershell -ExecutionPolicy Bypass -File scripts\install-windows-sync.ps1
#   Uninstall:  powershell -ExecutionPolicy Bypass -File scripts\install-windows-sync.ps1 -Uninstall
param([switch]$Uninstall)
$ErrorActionPreference = 'Stop'
$TaskName = 'AI instruction sync'

if ($Uninstall) {
  Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue
  Write-Output "Removed the '$TaskName' task. Your profile files keep their last copy; run sync_profiles.py remove to take it out."
  exit 0
}

$checkout = Split-Path -Parent $PSScriptRoot
$script = Join-Path $PSScriptRoot 'sync_profiles.py'
$log = Join-Path $env:LOCALAPPDATA 'ai-instruction-system\sync.log'
$pythonw = (Get-Command pyw.exe -ErrorAction SilentlyContinue).Source
if (-not $pythonw) { throw 'pyw.exe (the Python launcher) was not found. Install Python from python.org with the launcher, then run this again.' }

# Codex skills: install the plugin from GitHub main. The task's update keeps it current.
$codex = (Get-Command codex -ErrorAction SilentlyContinue).Source
if ($codex) {
  # Codex prints warnings on stderr; in Windows PowerShell 5.1 'Stop' would turn them into errors.
  $ErrorActionPreference = 'Continue'
  $marketplaces = codex plugin marketplace list 2>&1 | Out-String
  if ($LASTEXITCODE -ne 0) { throw "codex plugin marketplace list failed (exit $LASTEXITCODE): $marketplaces Update the Codex CLI (npm i -g @openai/codex), then run this again." }
  if ($marketplaces -notmatch 'instruction-library') {
    codex plugin marketplace add kylecoogan/ai-instruction-system --ref main
    if ($LASTEXITCODE -ne 0) { throw 'Adding the Codex marketplace failed. Run "git ls-remote https://github.com/kylecoogan/ai-instruction-system" to check your GitHub sign-in, then run this again.' }
  }
  codex plugin add ai-instruction-system@instruction-library
  if ($LASTEXITCODE -ne 0) { throw 'Installing the Codex plugin failed (see the message above). Run "codex plugin marketplace upgrade instruction-library", then run this again.' }
  $ErrorActionPreference = 'Stop'
} else {
  Write-Warning 'codex was not found on PATH, so the Codex skills plugin was not installed. Install the Codex CLI, then run this again.'
}

# Run once now, in this window, so any problem shows before the task is registered.
py -3 $script update --checkout $checkout --log $log
if ($LASTEXITCODE -eq 3) {
  Write-Warning "The profiles synced, but the Codex skills refresh failed. The task will retry every 5 minutes. See the error above."
} elseif ($LASTEXITCODE -ne 0) { throw "The first sync failed (exit $LASTEXITCODE). Fix the error above, then run this again." }

$action = New-ScheduledTaskAction -Execute $pythonw -Argument "-3 `"$script`" update --checkout `"$checkout`" --log `"$log`""
$atLogon = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
$every5 = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable `
  -ExecutionTimeLimit (New-TimeSpan -Minutes 4) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger @($atLogon, $every5) -Settings $settings `
  -Description 'Copies SYSTEM_PROMPT.md from GitHub main into ~/.claude/CLAUDE.md and ~/.codex/AGENTS.md, and refreshes the Codex skills plugin (ai-instruction-system).' -Force | Out-Null
Write-Output "Registered '$TaskName': at sign-in and every 5 minutes. Log: $log"
