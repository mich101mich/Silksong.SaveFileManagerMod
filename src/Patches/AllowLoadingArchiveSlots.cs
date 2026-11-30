using HarmonyLib;

namespace SaveFileManagerMod;

// ================================================================================
// Allow loading of save files after the 4 vanilla slots
// ================================================================================

public partial class SaveFileManagerPlugin
{
    [HarmonyPrefix]
	[HarmonyWrapSafe]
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

}