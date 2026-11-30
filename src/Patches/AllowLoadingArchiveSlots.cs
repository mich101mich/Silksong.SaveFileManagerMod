using HarmonyLib;

namespace SaveFileManagerMod;

// ================================================================================
// Allow loading of save files after the 4 vanilla slots
// ================================================================================

public partial class SaveFileManagerPlugin
{
    [HarmonyPrefix]
    [HarmonyPatch(typeof(Platform), nameof(Platform.IsSaveSlotIndexValid))]
    public static void Platform_IsSaveSlotIndexValid_Prefix(int slotIndex, ref bool __result, ref bool __runOriginal)
    {
        // Called whenever the game checks if a save slot index is valid.

        // I don't know why they do this check, they hardcoded all callers to use indices 0-3, and this just blocks
        // mods that want to add more than just 4 save slots. 🫤

        // This patch is redundant if you have MoreSaves active.

        __result = slotIndex >= 0;
        __runOriginal = false;
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(GameManager), nameof(GameManager.GetSaveStatsForSlot))]
    public static void GameManager_GetSaveStatsForSlot_Prefix()
    {
        // Called whenever the game retrieves save stats for a slot.

        // We don't actually need this call. However, during development we want to be able to hot-reload this plugin
        // using ScriptEngine. Since the original Platform.IsSaveSlotIndexValid is small, it will be JIT-inlined, meaning
        // the above patch won't be able to hook it.
        // Patching this method (the caller) as well forces a re-JIT, at which point the above patch will already be in place
        // and Harmony will set the NoInlining attribute on Platform.IsSaveSlotIndexValid.
    }
}