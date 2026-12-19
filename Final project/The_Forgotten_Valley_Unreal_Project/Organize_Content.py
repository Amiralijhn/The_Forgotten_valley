
import unreal

# True = preview only. False = move assets.
DRY_RUN = True

library = unreal.EditorAssetLibrary

groups = {
    "/Game/Blueprints/Treasure": [
        "Blueprints/BP_Treasure",
        "Blueprints/BP_Treasure_5",
        "Blueprints/BP_Treasure_5_fixed",
        "Blueprints/BP_Treasure_Epic",
        "Blueprints/BP_Treasure_Legendary",
        "Blueprints/BP_Treasure_Rare",
        "Blueprints/BP_HiddenTreasure",
    ],

    "/Game/Blueprints/Pickups": [
        "Blueprints/BP_ApplePickup",
        "Blueprints/BP_redApplePickup",
        "trap/BP_PoisonApple",
    ],

    "/Game/Blueprints/Traps": [
        "Blueprints/BP_SpikeTrap",
        "trap/BP_FireTrap",
        "trap/BP_FireNoFire",
    ],

    "/Game/Blueprints/Audio": [
        "Blueprints/BP_AudioManager",
        "Blueprints/BP_ForestAudioZone",
        "Blueprints/BP_WaterAudio",
    ],

    "/Game/Blueprints/Environment": [
        "Blueprints/BP_DayNightCycle",
        "Blueprints/BP_BridgeTrigger",
        "Blueprints/BP_VillageGate",
        "Blueprints/BP_WelcomeTrigger",
    ],

    "/Game/Blueprints/Quests": [
        "Blueprints/BP_FrozenPeakDiscovery",
        "Blueprints/BP_ScholarNote",
        "Blueprints/BP_Shrine",
    ],

    "/Game/UI": [
        "Blueprints/WBP_GameOver",
        "Blueprints/WBP_PauseMenu",
        "Blueprints/WBP_PlayerHUD",
        "Blueprints/WBP_QuestIndicator",
        "Blueprints/WBP_QuestJournal",
        "Blueprints/WBP_QuestTracker",
        "Blueprints/WBP_SettingsMenu",
        "Blueprints/WBP_Victory",
    ],
}

moves = []
errors = []

# Validate every asset before moving anything.
for folder, assets in groups.items():
    for asset in assets:
        source = "/Game/" + asset
        name = asset.split("/")[-1]
        destination = folder + "/" + name

        if not library.does_asset_exist(source):
            errors.append("Missing: " + source)
        elif library.does_asset_exist(destination):
            errors.append("Destination exists: " + destination)
        else:
            moves.append((source, destination))

if errors:
    for error in errors:
        unreal.log_error(error)

    raise RuntimeError("Validation failed. Nothing moved.")

unreal.log("Assets to move: " + str(len(moves)))

for source, destination in moves:
    unreal.log(source + " -> " + destination)

if DRY_RUN:
    unreal.log("PREVIEW COMPLETE. No assets moved.")

else:
    for folder in groups:
        library.make_directory(folder)

    moved = 0

    for source, destination in moves:
        if library.rename_asset(source, destination):
            moved += 1
            unreal.log("SUCCESS: " + destination)
        else:
            raise RuntimeError(
                "Move failed: " + source +
                ". Stopped after " + str(moved) + " moves."
            )

    unreal.log("COMPLETED: " + str(moved) + " assets moved.")
