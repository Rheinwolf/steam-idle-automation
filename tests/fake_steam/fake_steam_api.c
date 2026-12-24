/* Fake Steamworks library for tests. Compile with -DMODERN, -DLEGACY, -DCLIENT or -DNONE. */
#include <stdbool.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>

static int initialized = 0, shutdowns = 0, callbacks = 0, stored = 0, requested = 0;
static bool achieved[3] = {false, true, false};
static const char *names[3] = {"ACH_ONE", "ACH_TWO", "ACH_THREE"};
static int stats_obj = 42, client_obj = 7;

int fake_state(int which) {
    switch (which) { case 0: return initialized; case 1: return shutdowns; case 2: return callbacks;
    case 3: return stored; case 4: return requested; default: return achieved[0] + achieved[1] + achieved[2]; }
}

#ifdef MODERN
int SteamAPI_InitFlat(char *err) {
    const char *id = getenv("SteamAppId");
    if (!id || strcmp(id, "480") != 0) { strcpy(err, "No appID found"); return 1; }
    initialized = 1; return 0;
}
void *SteamAPI_SteamUserStats_v013(void) { return &stats_obj; }
#endif
#ifdef LEGACY
bool SteamAPI_Init(void) { if (!getenv("SteamAppId")) return false; initialized = 1; return true; }
void *SteamUserStats(void) { return &stats_obj; }
bool SteamAPI_ISteamUserStats_RequestCurrentStats(void *self) { requested = 1; return self == &stats_obj; }
#endif
#ifdef CLIENT
bool SteamAPI_Init(void) { if (!getenv("SteamAppId")) return false; initialized = 1; return true; }
void *SteamClient(void) { return &client_obj; }
int32_t SteamAPI_GetHSteamUser(void) { return 1; }
int32_t SteamAPI_GetHSteamPipe(void) { return 1; }
void *SteamAPI_ISteamClient_GetISteamUserStats(void *client, int32_t user, int32_t pipe, const char *ver) {
    if (client == &client_obj && user == 1 && pipe == 1 && ver && !strcmp(ver, "STEAMUSERSTATS_INTERFACE_VERSION011"))
        return &stats_obj;
    return NULL;
}
bool SteamAPI_ISteamUserStats_RequestCurrentStats(void *self) { requested = 1; return self == &stats_obj; }
#endif
void SteamAPI_RunCallbacks(void) { callbacks++; }
void SteamAPI_Shutdown(void) { shutdowns++; initialized = 0; }
uint32_t SteamAPI_ISteamUserStats_GetNumAchievements(void *self) {
#if defined(LEGACY) || defined(CLIENT)
    if (!requested) return 0;
#endif
    return self == &stats_obj ? 3 : 0;
}
const char *SteamAPI_ISteamUserStats_GetAchievementName(void *self, uint32_t i) { return i < 3 ? names[i] : NULL; }
bool SteamAPI_ISteamUserStats_GetAchievement(void *self, const char *n, bool *out) {
    for (int i = 0; i < 3; i++) if (!strcmp(n, names[i])) { *out = achieved[i]; return true; } return false; }
bool SteamAPI_ISteamUserStats_SetAchievement(void *self, const char *n) {
    for (int i = 0; i < 3; i++) if (!strcmp(n, names[i])) { achieved[i] = true; return true; } return false; }
bool SteamAPI_ISteamUserStats_StoreStats(void *self) { stored++; return true; }
#ifdef MODERN
void *SteamAPI_SteamApps_v008(void) { return &client_obj; }
bool SteamAPI_ISteamApps_BIsSubscribedApp(void *self, uint32_t appid) { return self == &client_obj && appid == 480; }
bool SteamAPI_ISteamApps_BIsDlcInstalled(void *self, uint32_t appid) { return self == &client_obj && appid == 481; }
static int32_t stat_kills = 7; static float stat_feet = 1.5f; static int resets = 0;
int fake_stat_kills(void) { return stat_kills; }
float fake_stat_feet(void) { return stat_feet; }
int fake_resets(void) { return resets; }
bool SteamAPI_ISteamUserStats_GetStatInt32(void *self, const char *n, int32_t *o) { if (strcmp(n, "KILLS")) return false; *o = stat_kills; return true; }
bool SteamAPI_ISteamUserStats_GetStatFloat(void *self, const char *n, float *o) { if (strcmp(n, "FEET")) return false; *o = stat_feet; return true; }
bool SteamAPI_ISteamUserStats_SetStatInt32(void *self, const char *n, int32_t v) { if (strcmp(n, "KILLS")) return false; stat_kills = v; return true; }
bool SteamAPI_ISteamUserStats_SetStatFloat(void *self, const char *n, float v) { if (strcmp(n, "FEET")) return false; stat_feet = v; return true; }
bool SteamAPI_ISteamUserStats_ResetAllStats(void *self, bool ach) { resets++; stat_kills = 0; stat_feet = 0.0f; if (ach) { achieved[0] = achieved[1] = achieved[2] = false; } return true; }
#endif
