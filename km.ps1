# km PowerShell wrapper that demonstrates cross-platform adaptation
param(
    [Parameter(ValueFromRemainingArguments=$true)]
    [string[]]$Arguments
)

# Get the directory where this script is located
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

# Call the main Python script with all arguments
& python (Join-Path $ScriptDir "km.py") @Arguments
