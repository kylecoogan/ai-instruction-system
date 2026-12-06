# Keep the local AI profiles on the latest SYSTEM_PROMPT.md.
# Registers a scheduled task for the signed-in user that runs sync_profiles.py update
# at sign-in and every 5 minutes, without a console window.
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

# Run once now, in this window, so any problem shows before the task is registered.
py -3 $script update --checkout $checkout --log $log
if ($LASTEXITCODE -ne 0) { throw "The first sync failed (exit $LASTEXITCODE). Fix the error above, then run this again." }

$action = New-ScheduledTaskAction -Execute $pythonw -Argument "-3 `"$script`" update --checkout `"$checkout`" --log `"$log`""
$atLogon = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
$every5 = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable `
  -ExecutionTimeLimit (New-TimeSpan -Minutes 2) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger @($atLogon, $every5) -Settings $settings `
  -Description 'Copies SYSTEM_PROMPT.md from GitHub main into ~/.claude/CLAUDE.md and ~/.codex/AGENTS.md (ai-instruction-system).' -Force | Out-Null
Write-Output "Registered '$TaskName': at sign-in and every 5 minutes. Log: $log"
