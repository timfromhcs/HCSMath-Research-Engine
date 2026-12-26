# Q-V21-9 restart: bounded stability (Q-V17-50) + telemetry (Q-V17-57) loops.
# Previous run segment stopped 2026-12-25T20:10:08Z (see STATUS.md gap note);
# this restart appends to the same ledgers so the final reports can disclose
# the gap segment explicitly. Cadence matches the original run (~60 s/iter,
# telemetry every 5th iteration). Stop with Ctrl+C / process termination.
$ErrorActionPreference = 'Continue'
Set-Location (Join-Path $PSScriptRoot '..')
$i = 0
while ($true) {
    & .\.venv\Scripts\python.exe scripts/loop_once.py --research --bound 20 `
        --attempt-log research/stability/q-v17-50/attempts.jsonl `
        >> research/stability/q-v17-50/stability.log 2>&1
    $code = $LASTEXITCODE
    $ts = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ')
    "$ts exit=$code" | Out-File -FilePath research/stability/q-v17-50/stability.log -Append -Encoding utf8
    $i++
    if ($i % 5 -eq 0) {
        & .\.venv\Scripts\python.exe scripts/operating_telemetry.py `
            --output research/stability/q-v17-57/telemetry.jsonl *> $null
    }
    Start-Sleep -Seconds 60
}
