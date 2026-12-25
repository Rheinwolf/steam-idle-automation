/* Fake steamclient library for tests: C++-style objects with virtual tables.
 * Slot numbers follow SteamClient017 and STEAMUSERSTATS_INTERFACE_VERSION012. */
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { void **vtable; } object_t;

static int pipes = 0, users = 0, released_pipes = 0, released_users = 0, stored = 0, requested = 0;
static int queued = 3, freed = 0;
static bool achieved[3] = {false, true, false};
static const char *names[3] = {"ACH_ONE", "ACH_TWO", "ACH_THREE"};
static char last_version[128];

int fake_state(int which) {
    switch (which) {
    case 0: return pipes; case 1: return users; case 2: return released_pipes; case 3: return released_users;
    case 4: return stored; case 5: return requested; case 6: return freed;
    default: return achieved[0] + achieved[1] + achieved[2];
    }
}
const char *fake_last_version(void) { return last_version; }

static int find(const char *n) { for (int i = 0; i < 3; i++) if (n && strcmp(n, names[i]) == 0) return i; return -1; }

/* ISteamUserStats v012 */
static bool us_request(object_t *self) { requested++; return true; }
static bool us_get(object_t *self, const char *n, bool *out) { int i = find(n); if (i < 0) return false; *out = achieved[i]; return true; }
/* v4.8.3: Steam says no to these (",ACH_ONE,"), as it does for the DLC of somebody else */
static bool refused(const char *n) {
    const char *no = getenv("FAKE_REFUSED");
    char want[64];
    snprintf(want, sizeof want, ",%s,", n);
    return no && strstr(no, want);
}
static bool us_set(object_t *self, const char *n) { int i = find(n); if (i < 0 || refused(n)) return false; achieved[i] = true; return true; }
static bool us_clear(object_t *self, const char *n) { int i = find(n); if (i < 0) return false; achieved[i] = false; return true; }
static bool us_get_time(object_t *self, const char *n, bool *out, uint32_t *t) { int i = find(n); if (i < 0) return false; *out = achieved[i]; *t = achieved[i] ? 1700000000u : 0; return true; }
/* v4.9.7: Steam's servers turn these down afterwards (",ACH_ONE,"): the client puts them back without a word */
static bool us_store(object_t *self) {
    const char *back = getenv("FAKE_TAKES_BACK");
    char want[64];
    stored++;
    for (int i = 0; back && i < 3; i++) {
        snprintf(want, sizeof want, ",%s,", names[i]);
        if (strstr(back, want)) achieved[i] = false;
    }
    return true;
}
static const char *us_attr(object_t *self, const char *n, const char *key) { return strcmp(key, "name") == 0 ? n : ""; }
static uint32_t us_num(object_t *self) { return 3; }
static const char *us_name(object_t *self, uint32_t i) { return i < 3 ? names[i] : NULL; }
/* stats (stats editor): slots 1-4 in GCC order (int32 first), 21 ResetAllStats */
static int32_t stat_kills = 7; static float stat_feet = 1.5f; static int resets = 0;
int fake_stat_kills(void) { return stat_kills; }
float fake_stat_feet(void) { return stat_feet; }
int fake_resets(void) { return resets; }
static bool us_get_i(object_t *self, const char *n, int32_t *o) { if (strcmp(n, "KILLS")) return false; *o = stat_kills; return true; }
static bool us_get_f(object_t *self, const char *n, float *o) { if (strcmp(n, "FEET")) return false; *o = stat_feet; return true; }
static bool us_set_i(object_t *self, const char *n, int32_t v) { if (strcmp(n, "KILLS")) return false; stat_kills = v; return true; }
static bool us_set_f(object_t *self, const char *n, float v) { if (strcmp(n, "FEET")) return false; stat_feet = v; return true; }
static bool us_reset(object_t *self, bool ach) { resets++; stat_kills = 0; stat_feet = 0.0f; if (ach) { achieved[0] = achieved[1] = achieved[2] = false; } return true; }
static void *stats_vtable[22] = {
    (void *)us_request, (void *)us_get_i, (void *)us_get_f, (void *)us_set_i, (void *)us_set_f, 0,
    (void *)us_get, (void *)us_set, (void *)us_clear, (void *)us_get_time,
    (void *)us_store, 0, (void *)us_attr, 0, (void *)us_num, (void *)us_name,
    0, 0, 0, 0, 0, (void *)us_reset,
};
static object_t stats_obj = {stats_vtable};

/* What "Steam" is doing right now (v3.9.8): first word of the file FAKE_STEAM_STATE (fixed when the
 * test compiles this library: -DFAKE_STEAM_STATE="path"), read at every call, so a test can log out or close a fake Steam while the program runs. */
#ifdef FAKE_STEAM_STATE
static bool state_is(const char *want) {
    char word[16] = "";
    FILE *f = fopen(FAKE_STEAM_STATE, "r");
    if (!f) return false;
    if (fscanf(f, "%15s", word) != 1) word[0] = 0;
    fclose(f);
    return strcmp(word, want) == 0;
}
#else
static bool state_is(const char *want) { return false; }
#endif

/* ISteamUser: 0 GetHSteamUser, 1 BLoggedOn */
static int32_t u_get(object_t *self) { return 1; }
static bool u_logged_on(object_t *self) { return !state_is("out") && !state_is("offline"); }
static void *user_vtable[2] = {(void *)u_get, (void *)u_logged_on};
static object_t user_obj = {user_vtable};
static void *c_user(object_t *self, int32_t user, int32_t pipe, const char *ver) {
    return strncmp(ver, "SteamUser0", 10) == 0 ? &user_obj : NULL;
}

/* ISteamClient017 */
static int32_t c_create_pipe(object_t *self) { return state_is("gone") ? 0 : ++pipes; }
static bool c_release_pipe(object_t *self, int32_t pipe) { released_pipes++; return true; }
static int32_t c_connect(object_t *self, int32_t pipe) {
    /* like the real one: without an AppID it connects although nobody is signed in */
    /* v4.1.8: no licence for these AppIDs (",220,400,"); everything else connects */
    const char *none = getenv("FAKE_NO_LICENCE"), *app = getenv("SteamAppId");
    if (none && app) {
        char want[24];
        snprintf(want, sizeof want, ",%s,", app);
        if (strstr(none, want)) return 0;
    }
    if (getenv("FAKE_NOT_LOGGED_IN") || (state_is("out") && getenv("SteamAppId"))) return 0;
    return ++users;
}
static void c_release_user(object_t *self, int32_t pipe, int32_t user) { released_users++; }
static void *c_user_stats(object_t *self, int32_t user, int32_t pipe, const char *ver) {
    strncpy(last_version, ver, sizeof last_version - 1);
    return (user && pipe && strcmp(ver, "STEAMUSERSTATS_INTERFACE_VERSION012") == 0) ? &stats_obj : NULL;
}
/* ISteamApps v008: 6 BIsSubscribedApp, 7 BIsDlcInstalled (v4.8.3). The account has the AppIDs in FAKE_OWNED (",1,2,"). */
static bool a_owns(object_t *self, uint32_t appid) {
    const char *owned = getenv("FAKE_OWNED");
    char want[24];
    snprintf(want, sizeof want, ",%u,", appid);
    return owned && strstr(owned, want);
}
static void *apps_vtable[8] = {0, 0, 0, 0, 0, 0, (void *)a_owns, (void *)a_owns};
static object_t apps_obj = {apps_vtable};
static void *c_apps(object_t *self, int32_t user, int32_t pipe, const char *ver) {
    return (user && pipe && strcmp(ver, "STEAMAPPS_INTERFACE_VERSION008") == 0) ? &apps_obj : NULL;
}
static void *client_vtable[16] = {
    (void *)c_create_pipe, (void *)c_release_pipe, (void *)c_connect, 0, (void *)c_release_user,
    (void *)c_user, 0, 0, 0, 0, 0, 0, 0, (void *)c_user_stats, 0, (void *)c_apps,
};
static object_t client_obj = {client_vtable};

void *CreateInterface(const char *name, int32_t *code) {
    if (strcmp(name, "SteamClient017") == 0) { if (code) *code = 0; return &client_obj; }
    if (code) *code = 1;
    return NULL;
}

typedef struct { int32_t user; int32_t callback; uint8_t *param; int32_t size; } callback_msg_t;
bool Steam_BGetCallback(int32_t pipe, callback_msg_t *msg, int32_t *call) {
    if (queued <= 0) return false;
    msg->user = 1; msg->callback = 1101; msg->param = NULL; msg->size = 0; *call = 0;
    return true;
}
bool Steam_FreeLastCallback(int32_t pipe) { queued--; freed++; return true; }
