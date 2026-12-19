<#
.SYNOPSIS
    Starts (or stops) the lightweight DCS Flight Controls Companion web dashboard (http://localhost:8765).
.PARAMETER Stop
    Stops any running DCS Companion server process.
.PARAMETER NoBrowser
    Starts the background server without opening a browser window.
#>
[CmdletBinding()]
param(
    [switch]$Stop,
    [switch]$NoBrowser
)

$ServerScript = Join-Path $PSScriptRoot "server.py"
$Url = "http://localhost:8765"

function Get-CompanionProcesses {
    Get-CimInstance Win32_Process -Filter "Name LIKE 'python%'" -ErrorAction SilentlyContinue |
        Where-Object { $_.CommandLine -like "*companion\server.py*" -or $_.CommandLine -like "*companion/server.py*" }
}

if ($Stop) {
    $procs = Get-CompanionProcesses
    if ($procs) {
        foreach ($p in $procs) {
            Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
        }
        Write-Host "[OK] Stopped DCS Flight Companion server." -ForegroundColor Yellow
    } else {
        Write-Host "[INFO] DCS Flight Companion server is not running." -ForegroundColor Gray
    }
    exit 0
}

$existing = Get-CompanionProcesses
if (-not $existing) {
    $pyw = (Get-Command pythonw.exe -ErrorAction SilentlyContinue).Source
    if (-not $pyw) { $pyw = (Get-Command python.exe -ErrorAction SilentlyContinue).Source }
    Start-Process -FilePath $pyw -ArgumentList "`"$ServerScript`"" -WindowStyle Hidden
    Start-Sleep -Milliseconds 600
    Write-Host "[OK] Started lightweight DCS Flight Companion server -> $Url" -ForegroundColor Green
} else {
    Write-Host "[OK] DCS Flight Companion server already running -> $Url" -ForegroundColor Cyan
}

$LanIp = (Get-NetIPAddress -AddressFamily IPv4 -ErrorAction SilentlyContinue |
    Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.254.*' -and $_.InterfaceAlias -notlike '*Loopback*' -and $_.InterfaceAlias -notlike '*vEthernet*' } |
    Select-Object -First 1 -ExpandProperty IPAddress)

if (-not $NoBrowser) {
    Start-Process $Url
}
if ($LanIp) {
    Write-Host "[iPAD]   Open on iPad Safari (Add to Home Screen): http://${LanIp}:8765/ipad" -ForegroundColor Green
}
Write-Host "[HUB]    Nest Hub display tab:                     $Url" -ForegroundColor Cyan
Write-Host "[REMOTE] Hub remote control:                       $Url/remote" -ForegroundColor Gray
