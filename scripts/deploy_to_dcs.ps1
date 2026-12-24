<#
.SYNOPSIS
    Deploys profiles and global view configs from this repository to your live DCS and Joystick Diagrams installations.
.PARAMETER Aircraft
    The specific aircraft module to deploy (e.g. "ka-50-iii", "ah-64d", "f-15c", "all"). Defaults to "all".
#>
[CmdletBinding()]
param (
    [string]$Aircraft = "all"
)

$DcsSavedGames = "$env:USERPROFILE\Saved Games\DCS"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$LiveVkbFileName = " VKBsim Gladiator EVO R   {AF3F6570-CFAF-11f1-8001-444553540000}.diff.lua"

Write-Host "=== DCS Flight Controls Deployment ===" -ForegroundColor Cyan

# 1. Global View.lua
$ViewSrc = "$RepoRoot\global\view\View.lua"
$ViewDstDir = "$DcsSavedGames\Config\View"
if (Test-Path $ViewSrc) {
    if (-not (Test-Path $ViewDstDir)) { New-Item -ItemType Directory -Force -Path $ViewDstDir | Out-Null }
    Copy-Item $ViewSrc "$ViewDstDir\View.lua" -Force
    Write-Host "[OK] Global View.lua deployed to $ViewDstDir\View.lua" -ForegroundColor Green
}

# 1b. Standardized Mouse Clickable Cockpit Profile (MOUSE_BTN5 across all seats/modules)
$MouseSrc = "$RepoRoot\global\mouse\Mouse.diff.lua"
if (Test-Path $MouseSrc) {
    foreach ($MouseFolder in @("Default", "AH-64D_BLK_II_PLT", "AH-64D_BLK_II_CPG", "Ka-50 III", "Ka-50")) {
        $MouseDstDir = "$DcsSavedGames\Config\Input\$MouseFolder\mouse"
        if (-not (Test-Path $MouseDstDir)) { New-Item -ItemType Directory -Force -Path $MouseDstDir | Out-Null }
        Copy-Item $MouseSrc "$MouseDstDir\Mouse.diff.lua" -Force
    }
    Write-Host "[OK] Standardized Mouse.diff.lua (MOUSE_BTN5 = Clickable Cockpit) deployed to Default, AH-64D PLT/CPG, Ka-50 III & Ka-50" -ForegroundColor Green
}

# 2. Joystick Diagrams Template
$SvgSrc = "$RepoRoot\global\templates\VKB-Sim Gladiator NXT R (Fixed).svg"
$SvgDstDir = "$env:APPDATA\Joystick Diagrams"
if (Test-Path $SvgSrc) {
    if (-not (Test-Path $SvgDstDir)) { New-Item -ItemType Directory -Force -Path $SvgDstDir | Out-Null }
    Copy-Item $SvgSrc "$SvgDstDir\VKB-Sim Gladiator NXT R (Fixed).svg" -Force
    Write-Host "[OK] Joystick Diagrams SVG template deployed to $SvgDstDir" -ForegroundColor Green
}

# 3. Aircraft Profiles
$ModulesDir = "$RepoRoot\modules"
if (Test-Path $ModulesDir) {
    Get-ChildItem -Directory $ModulesDir | ForEach-Object {
        $ModuleName = $_.Name
        if ($Aircraft -eq "all" -or $Aircraft -eq $ModuleName) {
            $ProfileDir = "$($_.FullName)\profiles"
            if (Test-Path $ProfileDir) {
                
                # Ka-50 III (and Ka-50 II legacy training missions)
                if ($ModuleName -eq "ka-50-iii") {
                    $Ka50Src = "$ProfileDir\VKB_Gladiator_EVO_R_Ka50_III_Profile.diff.lua"
                    if (Test-Path $Ka50Src) {
                        foreach ($Ka50Folder in @("Ka-50 III", "Ka-50")) {
                            $Ka50TargetDir = "$DcsSavedGames\Config\Input\$Ka50Folder\joystick"
                            if (-not (Test-Path $Ka50TargetDir)) { New-Item -ItemType Directory -Force -Path $Ka50TargetDir | Out-Null }
                            Copy-Item $Ka50Src "$Ka50TargetDir\$LiveVkbFileName" -Force
                            Write-Host "[OK] $Ka50Folder profile deployed to $Ka50TargetDir\$LiveVkbFileName" -ForegroundColor Green
                        }
                    }
                }

                # AH-64D Apache (Pilot & AI Menu)
                if ($ModuleName -eq "ah-64d") {
                    # 1. Pilot Joystick
                    $PltTargetDir = "$DcsSavedGames\Config\Input\AH-64D_BLK_II_PLT\joystick"
                    if (-not (Test-Path $PltTargetDir)) { New-Item -ItemType Directory -Force -Path $PltTargetDir | Out-Null }
                    $PltSrc = "$ProfileDir\VKB_Gladiator_EVO_R_AH64D_PLT_Profile.diff.lua"
                    if (Test-Path $PltSrc) {
                        Copy-Item $PltSrc "$PltTargetDir\$LiveVkbFileName" -Force
                        Write-Host "[OK] AH-64D Pilot profile deployed to $PltTargetDir\$LiveVkbFileName" -ForegroundColor Green
                    }

                    # 2. Copilot/Gunner (CP/G) Joystick
                    $CpgTargetDir = "$DcsSavedGames\Config\Input\AH-64D_BLK_II_CPG\joystick"
                    if (-not (Test-Path $CpgTargetDir)) { New-Item -ItemType Directory -Force -Path $CpgTargetDir | Out-Null }
                    $CpgSrc = "$ProfileDir\VKB_Gladiator_EVO_R_AH64D_CPG_Profile.diff.lua"
                    if (Test-Path $CpgSrc) {
                        Copy-Item $CpgSrc "$CpgTargetDir\$LiveVkbFileName" -Force
                        Write-Host "[OK] AH-64D CP/G profile deployed to $CpgTargetDir\$LiveVkbFileName" -ForegroundColor Green
                    }

                    # 2b. Copilot/Gunner (CP/G) Keyboard (TEDAC LHG/RHG backup bindings)
                    $CpgKbTargetDir = "$DcsSavedGames\Config\Input\AH-64D_BLK_II_CPG\keyboard"
                    if (-not (Test-Path $CpgKbTargetDir)) { New-Item -ItemType Directory -Force -Path $CpgKbTargetDir | Out-Null }
                    $CpgKbSrc = "$ProfileDir\Keyboard_AH64D_CPG_Profile.diff.lua"
                    if (Test-Path $CpgKbSrc) {
                        Copy-Item $CpgKbSrc "$CpgKbTargetDir\Keyboard.diff.lua" -Force
                        Write-Host "[OK] AH-64D CP/G Keyboard profile deployed to $CpgKbTargetDir\Keyboard.diff.lua" -ForegroundColor Green
                    }

                    # 3. George AI Menu Joystick (DCS uses AH-64D_BLK_II_AI_Menu as the InputProfiles key)
                    $AiTargetDir = "$DcsSavedGames\Config\Input\AH-64D_BLK_II_AI_Menu\joystick"
                    if (-not (Test-Path $AiTargetDir)) { New-Item -ItemType Directory -Force -Path $AiTargetDir | Out-Null }
                    $AiSrc = "$ProfileDir\VKB_Gladiator_EVO_R_AH64D_AI_Menu_Profile.diff.lua"
                    if (Test-Path $AiSrc) {
                        Copy-Item $AiSrc "$AiTargetDir\$LiveVkbFileName" -Force
                        Write-Host "[OK] AH-64D George AI Menu profile deployed to $AiTargetDir\$LiveVkbFileName" -ForegroundColor Green
                    }
                }

                # F-15C Eagle (Flaming Cliffs)
                if ($ModuleName -eq "f-15c") {
                    $F15Src = "$ProfileDir\VKB_Gladiator_EVO_R_F15C_Profile.diff.lua"
                    if (Test-Path $F15Src) {
                        $F15TargetDir = "$DcsSavedGames\Config\Input\F-15C\joystick"
                        if (-not (Test-Path $F15TargetDir)) { New-Item -ItemType Directory -Force -Path $F15TargetDir | Out-Null }
                        Copy-Item $F15Src "$F15TargetDir\$LiveVkbFileName" -Force
                        Write-Host "[OK] F-15C profile deployed to $F15TargetDir\$LiveVkbFileName" -ForegroundColor Green
                    }
                }
            }
        }
    }
}

# 4. Automatic Diagram Rendering & Kneeboard Sync
$ExportScript = "$RepoRoot\scripts\export_diagram.py"
if (Test-Path $ExportScript) {
    Write-Host "--- Rendering & Syncing Visual Diagrams ---" -ForegroundColor Cyan
    python $ExportScript $Aircraft
}

# 5. Springless Helicopter Trimmer Settings (options.lua)
$OptionsFile = "$DcsSavedGames\Config\options.lua"
if (Test-Path $OptionsFile) {
    $content = Get-Content $OptionsFile -Raw
    $modified = $false
    if ($content -match '\["AH64CyclicTrimmingMethod"\] = [01]') {
        $content = $content -replace '\["AH64CyclicTrimmingMethod"\] = \d+', '["AH64CyclicTrimmingMethod"] = 2'
        $modified = $true
    }
    if ($content -match '\["AH64PedalsTrimmingMethod"\] = [02]') {
        $content = $content -replace '\["AH64PedalsTrimmingMethod"\] = \d+', '["AH64PedalsTrimmingMethod"] = 1'
        $modified = $true
    }
    if ($content -match '\["Ka50TrimmingMethod"\] = [01]') {
        $content = $content -replace '\["Ka50TrimmingMethod"\] = \d+', '["Ka50TrimmingMethod"] = 2'
        $modified = $true
    }
    if ($content -match '\["Ka50RudderTrimmer"\] = true') {
        $content = $content -replace '\["Ka50RudderTrimmer"\] = true', '["Ka50RudderTrimmer"] = false'
        $modified = $true
    }
    if ($content -match '\["Ka50PedalsYawReqReset"\] = true') {
        $content = $content -replace '\["Ka50PedalsYawReqReset"\] = true', '["Ka50PedalsYawReqReset"] = false'
        $modified = $true
    }
    if ($modified) {
        Set-Content -Path $OptionsFile -Value $content -NoNewline
        Write-Host "[OK] DCS options.lua verified: Cyclic Trimming Method = 2 (Without Springs and FFB), AH-64D Pedals Trimming Method = 1 (Central Position Trimmer Mode)" -ForegroundColor Green
    } else {
        Write-Host "[OK] DCS options.lua trimmer settings already configured for springless cyclic." -ForegroundColor Green
    }
}

# 6. Disable Phantom TrackIR / Headtracker Override (so POV Hat, Center View, and Mouse Look work)
$DisabledLua = "$DcsSavedGames\Config\Input\disabled.lua"
$DisabledContent = @"
local disabled = {
	["devices"] = {
		["TrackIR"] = true,
	},
	["pnp"] = false,
}
return disabled
"@
Set-Content -Path $DisabledLua -Value $DisabledContent -NoNewline
Write-Host "[OK] TrackIR disabled in $DisabledLua (prevents phantom headtracker from locking camera)" -ForegroundColor Green

# 7. DCS Flight Companion Telemetry Hook (Export.lua — preserves SRS and other existing hooks)
$CompanionExportSrc = "$RepoRoot\companion\dcs_companion_export.lua"
if (Test-Path $CompanionExportSrc) {
    $CompanionDstDir = "$DcsSavedGames\Scripts\DCS-FlightCompanion"
    if (-not (Test-Path $CompanionDstDir)) { New-Item -ItemType Directory -Force -Path $CompanionDstDir | Out-Null }
    Copy-Item $CompanionExportSrc "$CompanionDstDir\dcs_companion_export.lua" -Force

    $ExportLuaPath = "$DcsSavedGames\Scripts\Export.lua"
    $HookLine = "pcall(function() local lfs=require('lfs');dofile(lfs.writedir()..[[Scripts\DCS-FlightCompanion\dcs_companion_export.lua]]); end,nil)"
    if (Test-Path $ExportLuaPath) {
        $existingExport = Get-Content $ExportLuaPath -Raw
        if ($existingExport -notmatch "dcs_companion_export\.lua") {
            Add-Content -Path $ExportLuaPath -Value "`r`n$HookLine"
            Write-Host "[OK] Appended DCS Flight Companion hook to $ExportLuaPath (SRS preserved)" -ForegroundColor Green
        } else {
            Write-Host "[OK] DCS Flight Companion hook already present in $ExportLuaPath" -ForegroundColor Green
        }
    } else {
        Set-Content -Path $ExportLuaPath -Value $HookLine
        Write-Host "[OK] Created $ExportLuaPath with DCS Flight Companion hook" -ForegroundColor Green
    }
}

Write-Host "Deployment & Export complete!" -ForegroundColor Green
