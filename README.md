repeat task.wait() until game:IsLoaded() and game.Players.LocalPlayer

getgenv().Settings = {
    AutoFarm = false,
    FastAttack = false,
    AutoBuso = true,
    AutoObservation = false,
    AutoV4 = false,
    AutoV3 = false,
    SeaEvent = false,
    SelectMethod = "Level Farm",
    AttackDistance = 300,
    TweenSpeed = 350
}

local OrionLib = loadstring(game:HttpGet('https://raw.githubusercontent.com/shlexware/Orion/main/source'))()
local Window = OrionLib:MakeWindow({
    Name = "Banana Cat Hub | Blox Fruits", 
    HidePremium = false, 
    SaveConfig = true, 
    ConfigFolder = "BananaConfig"
})

local FarmTab = Window:MakeTab({Name = "Farming", Icon = "rbxassetid://4483345998", PremiumOnly = false})
local FarmSection = FarmTab:AddSection({Name = "Main Farm Settings"})

FarmSection:AddToggle({
    Name = "Start Auto Farm",
    Default = getgenv().Settings.AutoFarm,
    Callback = function(Value)
        getgenv().Settings.AutoFarm = Value
    end
})

FarmSection:AddToggle({
    Name = "Fast Attack / Auto Click",
    Default = getgenv().Settings.FastAttack,
    Callback = function(Value)
        getgenv().Settings.FastAttack = Value
    end
})

FarmSection:AddDropdown({
    Name = "Select Method Farm",
    Default = "Level Farm",
    Options = {"Level Farm", "Nearest Mob", "Bone Farm", "Katakuri Farm"},
    Callback = function(Value)
        getgenv().Settings.SelectMethod = Value
    end
})

local SeaTab = Window:MakeTab({Name = "Sea Events", Icon = "rbxassetid://4483345998", PremiumOnly = false})
local SeaSection = SeaTab:AddSection({Name = "Auto Sea Event"})

SeaSection:AddToggle({
    Name = "Auto Sea Event (Sea Beast / Ship)",
    Default = getgenv().Settings.SeaEvent,
    Callback = function(Value)
        getgenv().Settings.SeaEvent = Value
    end
})

local CombatTab = Window:MakeTab({Name = "Combat Settings", Icon = "rbxassetid://4483345998", PremiumOnly = false})
local BuffSection = CombatTab:AddSection({Name = "Auto Buffs"})

BuffSection:AddToggle({
    Name = "Auto Turn On Buso Haki",
    Default = getgenv().Settings.AutoBuso,
    Callback = function(Value)
        getgenv().Settings.AutoBuso = Value
    end
})

BuffSection:AddToggle({
    Name = "Auto Turn On Observation",
    Default = getgenv().Settings.AutoObservation,
    Callback = function(Value)
        getgenv().Settings.AutoObservation = Value
    end
})

BuffSection:AddToggle({
    Name = "Auto Turn On Race V3",
    Default = getgenv().Settings.AutoV3,
    Callback = function(Value)
        getgenv().Settings.AutoV3 = Value
    end
})

BuffSection:AddToggle({
    Name = "Auto Turn On Race V4",
    Default = getgenv().Settings.AutoV4,
    Callback = function(Value)
        getgenv().Settings.AutoV4 = Value
    end
})

task.spawn(function()
    while task.wait(0.01) do
        if getgenv().Settings.FastAttack then
            pcall(function()
                local player = game.Players.LocalPlayer
                local char = player.Character
                if char and char:FindFirstChildOfClass("Tool") then
                    local virtualInput = game:GetService("VirtualInputManager")
                    virtualInput:SendMouseButtonEvent(0, 0, 0, true, game, 0)
                    virtualInput:SendMouseButtonEvent(0, 0, 0, false, game, 0)
                end
            end)
        end
    end
end)

task.spawn(function()
    while task.wait(1) do
        if getgenv().Settings.AutoBuso then
            pcall(function()
                local char = game.Players.LocalPlayer.Character
                if char and not char:FindFirstChild("HasBuso") then
                    game:GetService("ReplicatedStorage").Remotes.CommE:FireServer("Buso")
                end
            end)
        end
        if getgenv().Settings.AutoV3 then
            pcall(function()
                game:GetService("ReplicatedStorage").Remotes.CommE:FireServer("ActivateAbility")
            end)
        end
    end
end)

task.spawn(function()
    while task.wait(0.2) do
        if getgenv().Settings.AutoFarm then
            pcall(function()
                local player = game.Players.LocalPlayer
                local level = player.Data.Level.Value
            end)
        end
    end
end)

task.spawn(function()
    while task.wait(0.5) do
        if getgenv().Settings.SeaEvent then
            pcall(function()
            end)
        end
    end
end)

OrionLib:Init()
