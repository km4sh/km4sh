# km PowerShell wrapper
param(
    [Parameter(ValueFromRemainingArguments=$true)]
    [string[]]$Arguments
)

python "D:\private\km4sh\scripts\km.py" @Arguments
