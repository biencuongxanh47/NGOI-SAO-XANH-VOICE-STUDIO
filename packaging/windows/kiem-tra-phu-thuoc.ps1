$ErrorActionPreference = 'Continue'
$Root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$Frontend = Join-Path $Root 'app-desktop\cit-voice-app'
$Results = @()
function Add-Result($Name, $Ok, $Detail) {
  $script:Results += [pscustomobject]@{ Check=$Name; Status=if($Ok){'OK'}else{'MISSING'}; Detail=$Detail }
}
$Py = Get-Command python -ErrorAction SilentlyContinue
Add-Result 'Python' ([bool]$Py) $(if($Py){$Py.Source}else{'Không tìm thấy python'})
$Uv = Get-Command uv -ErrorAction SilentlyContinue
Add-Result 'uv' ([bool]$Uv) $(if($Uv){$Uv.Source}else{'Không tìm thấy uv'})
$Node = Get-Command node -ErrorAction SilentlyContinue
Add-Result 'Node.js' ([bool]$Node) $(if($Node){$Node.Source}else{'Không tìm thấy node'})
$Npm = Get-Command npm.cmd -ErrorAction SilentlyContinue
if(-not $Npm){ $Npm = Get-Command npm -ErrorAction SilentlyContinue }
Add-Result 'npm' ([bool]$Npm) $(if($Npm){$Npm.Source}else{'Không tìm thấy npm'})
$VenvPy = Join-Path $Root '.venv\Scripts\python.exe'
Add-Result 'Project venv' (Test-Path $VenvPy) $VenvPy
$NodeModules = Join-Path $Frontend 'node_modules'
$ReactTypes = Join-Path $NodeModules '@types\react\index.d.ts'
$NodeTypes = Join-Path $NodeModules '@types\node\index.d.ts'
Add-Result 'Frontend node_modules' (Test-Path $NodeModules) $NodeModules
Add-Result 'TypeScript CLI' (Test-Path (Join-Path $NodeModules '.bin\tsc.cmd')) (Join-Path $NodeModules '.bin\tsc.cmd')
Add-Result 'Vite CLI' (Test-Path (Join-Path $NodeModules '.bin\vite.cmd')) (Join-Path $NodeModules '.bin\vite.cmd')
Add-Result 'Frontend build output' (Test-Path (Join-Path $Frontend 'dist\index.html')) (Join-Path $Frontend 'dist\index.html')
Add-Result '@types/react' (Test-Path $ReactTypes) $ReactTypes
Add-Result '@types/node' (Test-Path $NodeTypes) $NodeTypes
$Lock = Join-Path $Frontend 'package-lock.json'
$Pkg = Join-Path $Frontend 'package.json'
$LockOk = $false
if((Test-Path $Lock) -and (Test-Path $Pkg)){
  try { $a=Get-Content $Pkg -Raw | ConvertFrom-Json; $b=Get-Content $Lock -Raw | ConvertFrom-Json; $LockOk=($a.name -eq $b.name -and $a.name -eq $b.packages.''.name) } catch {}
}
Add-Result 'npm lock metadata' $LockOk 'package.json và package-lock.json phải cùng tên package'
if($Py){
  $PythonExe=$Py.Source
  $mods=@('fastapi','uvicorn','onnxruntime','soundfile','numpy','sea_g2p','webview','huggingface_hub','tokenizers','kaldi_native_fbank','soxr')
  foreach($m in $mods){
    $out=& $PythonExe -c "import importlib.util; print(bool(importlib.util.find_spec('$m')))" 2>$null
    Add-Result "Python module: $m" ($out -eq 'True') $(if($out -eq 'True'){'Có'}else{'Chưa có trong Python mặc định'})
  }
}
$Results | Format-Table -AutoSize
$Missing=@($Results | Where-Object Status -eq 'MISSING')
Write-Host "`nTong kiem tra: $($Results.Count); con thieu: $($Missing.Count)" -ForegroundColor Cyan
if($Missing.Count -gt 0){ exit 2 } else { exit 0 }
