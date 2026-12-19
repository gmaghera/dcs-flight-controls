-- DCS Flight Controls Companion - Lightweight Telemetry Exporter
-- Streams aircraft, ground speed, AGL altitude, heading, and VVI over UDP to 127.0.0.1:8766 at ~2.5 Hz.
-- Safely chains onto any existing Export.lua hooks (such as DCS-SRS).

local _prevExportStart = LuaExportStart
local _prevExportAfterNextFrame = LuaExportAfterNextFrame
local _prevExportStop = LuaExportStop

local _companionSocket = nil
local _companionLastSend = -1
local _companionInterval = 0.4 -- seconds (~2.5 Hz, lightweight)

function LuaExportStart()
    if _prevExportStart then pcall(_prevExportStart) end
    pcall(function()
        package.path  = package.path  .. ";.\\LuaSocket\\?.lua"
        package.cpath = package.cpath .. ";.\\LuaSocket\\?.dll"
        local socket = require("socket")
        _companionSocket = socket.udp()
        _companionSocket:settimeout(0)
        _companionSocket:setpeername("127.0.0.1", 8766)
        _companionLastSend = -1
    end)
end

function LuaExportAfterNextFrame()
    if _prevExportAfterNextFrame then pcall(_prevExportAfterNextFrame) end
    pcall(function()
        if not _companionSocket then return end
        local now = LoGetModelTime() or 0
        if now - _companionLastSend < _companionInterval then return end
        _companionLastSend = now

        local selfData = LoGetSelfData()
        local aircraft = (selfData and selfData.Name) or "UNKNOWN"
        local seat = -1
        if get_param_handle then
            local ok, h = pcall(get_param_handle, "SEAT")
            if ok and h then
                local ok2, v = pcall(function() return h:get() end)
                if ok2 and type(v) == "number" then
                    seat = math.floor(v + 0.5)
                end
            end
        end
        local hdg = 0
        if selfData and selfData.Heading then
            hdg = math.floor((math.deg(selfData.Heading) % 360) + 0.5)
            if hdg == 360 then hdg = 0 end
        end

        local agl_m = LoGetAltitudeAboveGroundLevel() or 0
        local msl_m = LoGetAltitudeAboveSeaLevel() or 0
        local ias_ms = LoGetIndicatedAirSpeed() or 0
        local vvi_ms = LoGetVerticalVelocity() or 0
        local vel = LoGetVectorVelocity()
        local gs_ms = 0
        if vel then
            gs_ms = math.sqrt((vel.x or 0)^2 + (vel.z or 0)^2)
        end

        local agl_ft = math.floor(agl_m * 3.28084 + 0.5)
        local msl_ft = math.floor(msl_m * 3.28084 + 0.5)
        local gs_kts = math.floor(gs_ms * 1.94384 + 0.5)
        local ias_kts = math.floor(ias_ms * 1.94384 + 0.5)
        local vvi_fpm = math.floor(vvi_ms * 196.8504 + 0.5)

        local payload = string.format(
            '{"aircraft":"%s","seat":%d,"gs_kts":%d,"ias_kts":%d,"agl_ft":%d,"msl_ft":%d,"hdg":%d,"vvi_fpm":%d,"t":%.1f}',
            aircraft, seat, gs_kts, ias_kts, agl_ft, msl_ft, hdg, vvi_fpm, now
        )
        _companionSocket:send(payload)
    end)
end

function LuaExportStop()
    pcall(function()
        if _companionSocket then
            _companionSocket:send('{"aircraft":"NONE","stopped":true}')
            _companionSocket:close()
            _companionSocket = nil
        end
    end)
    if _prevExportStop then pcall(_prevExportStop) end
end
