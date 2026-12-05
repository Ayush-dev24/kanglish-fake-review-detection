#!/usr/bin/env pwsh
# Launch KangLens with the local project environment when available.
$ErrorActionPreference = "Stop"
$python = Join-Path $PSScriptRoot "..\.venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) {
    $python = "python"
}
& $python -B (Join-Path $PSScriptRoot "launch.py") @args
exit $LASTEXITCODE
