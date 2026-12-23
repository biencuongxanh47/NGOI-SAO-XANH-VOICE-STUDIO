# NGOI SAO XANH VOICE STUDIO - Windows preflight diagnostic
# Read-only: does not install, delete, or modify user data.
$ErrorActionPreference = 'Continue'
$Root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$Stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$Out = Join-Path $Root "BAO_CAO_KIEM_TRA_WINDOWS_$Stamp.txt"
$Lines = New-Object System.Collections.Generic.List[string]
function Add-Line([string]$Text) { $Lines.Add($Text) | Out-Null; Write-Host $Text }
function Check-Command([string]$Name) {
  $c = Get-Command $Name -ErrorAction SilentlyContinue
  if ($c) { Add-Line("[CO] {0}: {1}" -f $Name, $c.Source) }
  else { Add-Line("[THIEU] {0}: khong tim thay" -f $Name) }
}
Add-Line '=== NGOI SAO XANH VOICE STUDIO - KIEM TRA WINDOWS ==='
Add-Line ("Thoi diem: {0}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Add-Line ("May: {0}" -f $env:COMPUTERNAME)
Add-Line ("Windows: {0}" -f (Get-CimInstance Win32_OperatingSystem | Select-Object -ExpandProperty Caption))
$cpu = Get-CimInstance Win32_Processor | Select-Object -First 1
Add-Line ("CPU: {0}" -f $cpu.Name)
$ram = [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB, 2)
Add-Line ("RAM vat ly: {0} GB" -f $ram)
Check-Command 'python'
Check-Command 'py'
Check-Command 'uv'
Check-Command 'node'
Check-Command 'npm'
$py = Join-Path $Root '.venv\Scripts\python.exe'
if (Test-Path $py) {
  Add-Line '[CO] .venv\Scripts\python.exe'
  & $py --version 2>&1 | ForEach-Object { Add-Line("Python venv: $_") }
  & $py -c "import importlib.util as u; mods=['fastapi','uvicorn','onnxruntime','soundfile','vieneu','sea_g2p','webview','pytest']; [print(('CO' if u.find_spec(m) else 'THIEU') + ': ' + m) for m in mods]" 2>&1 | ForEach-Object { Add-Line($_.ToString()) }
} else { Add-Line '[THIEU] Moi truong .venv cua du an' }
$front = Join-Path $Root 'app-desktop\cit-voice-app\node_modules'
if (Test-Path $front) { Add-Line '[CO] Frontend node_modules' } else { Add-Line '[THIEU] Frontend node_modules - chua the build giao dien' }
$dist = Join-Path $Root 'app-desktop\cit-voice-app\dist'
if (Test-Path $dist) { Add-Line '[CO] Frontend dist' } else { Add-Line '[THIEU] Frontend dist - can build truoc khi dong goi' }
$modelRoot = Join-Path $Root 'models'
if (Test-Path $modelRoot) {
  $onnx = Get-ChildItem $modelRoot -Recurse -File -Filter '*.onnx' -ErrorAction SilentlyContinue
  Add-Line ("Model ONNX tim thay: {0}" -f @($onnx).Count)
  foreach ($f in ($onnx | Select-Object -First 12)) { Add-Line ("  - {0} ({1} MB)" -f $f.FullName, [math]::Round($f.Length/1MB,1)) }
} else { Add-Line '[THIEU] Thu muc models' }
foreach ($drive in @('C:', 'D:')) {
  try { $d = Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='$drive'"; if ($d) { Add-Line ("O {0} con trong: {1} GB" -f $drive, [math]::Round($d.FreeSpace/1GB,2)) } } catch {}
}
Add-Line '--- Danh gia so bo ---'
if ($ram -lt 8) { Add-Line '[CAN_LUU_Y] RAM duoi 8 GB; can giam kich thuoc van ban va dong ung dung nen.' }
else { Add-Line '[OK] RAM dat nguong toi thieu 8 GB de bat dau thu CPU; hieu nang con phu thuoc model.' }
Add-Line 'Luu y: bao cao nay chi kiem tra moi truong va su hien dien cua file model; khong xac nhan model nap duoc hay chat luong am thanh.'
$Lines | Set-Content -Path $Out -Encoding UTF8
Write-Host "`nDa luu bao cao: $Out" -ForegroundColor Green
