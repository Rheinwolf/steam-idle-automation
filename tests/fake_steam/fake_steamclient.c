/* Fake steamclient library for tests: C++-style objects with virtual tables.
 * Slot numbers follow SteamClient017 and STEAMUSERSTATS_INTERFACE_VERSION012. */
#include <stdbool.h>
#include <stdint.h>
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
static bool us_set(object_t *self, const char *n) { int i = find(n); if (i < 0) return false; achieved[i] = true; return true; }
static bool us_clear(object_t *self, const char *n) { int i = find(n); if (i < 0) return false; achieved[i] = false; return true; }
static bool us_get_time(object_t *self, const char *n, bool *out, uint32_t *t) { int i = find(n); if (i < 0) return false; *out = achieved[i]; *t = achieved[i] ? 1700000000u : 0; return true; }
static bool us_store(object_t *self) { stored++; return true; }
static const char *us_attr(object_t *self, const char *n, const char *key) { return strcmp(key, "name") == 0 ? n : ""; }
static uint32_t us_num(object_t *self) { return 3; }
static const char *us_name(object_t *self, uint32_t i) { return i < 3 ? names[i] : NULL; }
static void *stats_vtable[16] = {
    (void *)us_request, 0, 0, 0, 0, 0, (void *)us_get, (void *)us_set, (void *)us_clear, (void *)us_get_time,
    (void *)us_store, 0, (void *)us_attr, 0, (void *)us_num, (void *)us_name,
};
static object_t stats_obj = {stats_vtable};

/* ISteamClient017 */
static int32_t c_create_pipe(object_t *self) { return ++pipes; }
static bool c_release_pipe(object_t *self, int32_t pipe) { released_pipes++; return true; }
static int32_t c_connect(object_t *self, int32_t pipe) { if (getenv("FAKE_NOT_LOGGED_IN")) return 0; return ++users; }
static void c_release_user(object_t *self, int32_t pipe, int32_t user) { released_users++; }
static void *c_user_stats(object_t *self, int32_t user, int32_t pipe, const char *ver) {
    strncpy(last_version, ver, sizeof last_version - 1);
    return (user && pipe && strcmp(ver, "STEAMUSERSTATS_INTERFACE_VERSION012") == 0) ? &stats_obj : NULL;
}
static void *client_vtable[14] = {
    (void *)c_create_pipe, (void *)c_release_pipe, (void *)c_connect, 0, (void *)c_release_user,
    0, 0, 0, 0, 0, 0, 0, 0, (void *)c_user_stats,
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
