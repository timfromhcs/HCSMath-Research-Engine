# Build wheel + Windows EXE + Inno installer (Windows, PowerShell).
# Prereqs: pip install "pyinstaller>=6,<8" "build==1.6.1"; Inno Setup 6 (ISCC.exe on PATH or default location).
$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

# Q-V17-28 / G17: deterministic epoch from HEAD commit for reproducible wheels.
# A clean `git archive` export has no .git directory; allow an explicit epoch
# there and fail closed instead of silently building with an empty value.
if (-not $env:SOURCE_DATE_EPOCH) {
  $env:SOURCE_DATE_EPOCH = & git log -1 --format=%ct
  if ($LASTEXITCODE -ne 0 -or -not $env:SOURCE_DATE_EPOCH) {
    throw "SOURCE_DATE_EPOCH is required when HEAD is unavailable"
  }
}

Write-Host "== Wheel =="
python -m build --wheel --outdir dist-test .
if ($LASTEXITCODE -ne 0) { throw "wheel build failed" }

# Q-V17-59: hash-randomized set iteration changes base_library.zip entry order.
# Set this for the child PyInstaller process, not just for the current shell.
$env:PYTHONHASHSEED = "0"

Write-Host "== EXE (PyInstaller onefile) =="
python -m PyInstaller --onefile --windowed --name HCSMath `
  --icon "$PWD\packaging\hcsmath.ico" --paths src `
  --distpath dist-exe --workpath build-exe --specpath packaging `
  packaging/hcsmath_app.py
if ($LASTEXITCODE -ne 0) { throw "exe build failed" }

Write-Host "== EXE smoke test =="
$p = Start-Process dist-exe/HCSMath.exe -ArgumentList '--check','--port','8791' -Wait -PassThru -WindowStyle Hidden
if ($p.ExitCode -ne 0) { throw "exe smoke test failed" }
Write-Host "EXE smoke test OK"

Write-Host "== Installer (Inno Setup) =="
$iscc = (Get-Command ISCC.exe -ErrorAction SilentlyContinue).Source
if (-not $iscc -or -not (Test-Path $iscc)) {
  $iscc = "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
}
if (-not (Test-Path $iscc)) { $iscc = "C:\Program Files\Inno Setup 6\ISCC.exe" }
if (-not (Test-Path $iscc)) { $iscc = "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe" }
if (-not (Test-Path $iscc)) { throw "ISCC.exe (Inno Setup 6) not found" }
# Q-V17-59: Inno includes input mtimes in its compressed setup data. Normalize
# all inputs so identical bytes produce identical installers across directories.
python scripts/normalize_inno_inputs.py --root "$PWD" --epoch "$env:SOURCE_DATE_EPOCH"
if ($LASTEXITCODE -ne 0) { throw "Inno input normalization failed" }
$version = (Get-Content VERSION -Raw).Trim()
& $iscc "/DMyAppVersion=$version" packaging/hcsmath.iss
if ($LASTEXITCODE -ne 0) { throw "installer build failed" }
Write-Host "Done: dist-test/*.whl, dist-exe/HCSMath.exe, dist-installer/HCSMath-Setup.exe"
