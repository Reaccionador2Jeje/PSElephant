#include "pselephant/core.h"
#include <stddef.h>
#include <string.h>
static int copy_field(char *dst, size_t cap, const char *src) {
    size_t n;
    if (!dst || !src || !cap) return 0;
    n = strlen(src);
    if (!n || n >= cap) return 0;
    memcpy(dst, src, n + 1u);
    return 1;
}
int pse_state_is_valid(const PSE_State *s) {
    return s && s->category_count && s->category_count <= PSE_MAX_CATEGORIES &&
        s->category < s->category_count && s->item_count[s->category] &&
        s->item < s->item_count[s->category];
}
void pse_state_init(PSE_State *s, uint8_t n, const uint8_t *counts) {
    uint8_t i;
    if (!s) return;
    memset(s, 0, sizeof(*s));
    if (!n || n > PSE_MAX_CATEGORIES || !counts) return;
    s->category_count = n;
    for (i=0; i<n; ++i) s->item_count[i] = counts[i] > PSE_MAX_ITEMS ? PSE_MAX_ITEMS : counts[i];
    if (!s->item_count[0]) s->category_count = 0;
}
PSE_Action pse_move_category(PSE_State *s, int d) {
    if (!pse_state_is_valid(s) || !d) return PSE_ACTION_NONE;
    s->detail_open=0; s->help_open=0;
    s->category = d<0 ? (uint8_t)((s->category+s->category_count-1)%s->category_count) : (uint8_t)((s->category+1)%s->category_count);
    if (s->item >= s->item_count[s->category]) s->item=0;
    return PSE_ACTION_CATEGORY_CHANGED;
}
PSE_Action pse_move_item(PSE_State *s, int d) {
    uint8_t n;
    if (!pse_state_is_valid(s) || s->detail_open || !d) return PSE_ACTION_NONE;
    n=s->item_count[s->category];
    s->item=d<0 ? (uint8_t)((s->item+n-1)%n) : (uint8_t)((s->item+1)%n);
    return PSE_ACTION_ITEM_CHANGED;
}
PSE_Action pse_open(PSE_State *s) {
    if (!pse_state_is_valid(s) || s->help_open || s->detail_open) return PSE_ACTION_NONE;
    s->detail_open=1; return PSE_ACTION_OPENED;
}
PSE_Action pse_back(PSE_State *s) {
    if (!s) return PSE_ACTION_NONE;
    if (s->help_open) { s->help_open=0; return PSE_ACTION_CLOSED; }
    if (s->detail_open) { s->detail_open=0; return PSE_ACTION_CLOSED; }
    return PSE_ACTION_NONE;
}
PSE_Action pse_toggle_help(PSE_State *s) {
    if (!pse_state_is_valid(s)) return PSE_ACTION_NONE;
    s->help_open=(uint8_t)!s->help_open;
    if (s->help_open) s->detail_open=0;
    return PSE_ACTION_HELP_TOGGLED;
}
void pse_apps_init(PSE_AppInventory *db) {
    if (db) memset(db, 0, sizeof(*db));
}
int pse_app_id_is_valid(const char *id) {
    size_t i, n;
    int segment_start = 1, segments = 0;
    if (!id) return 0;
    n = strlen(id);
    if (!n || n > PSE_APP_ID_MAX) return 0;
    for (i=0; i<n; ++i) {
        unsigned char c = (unsigned char)id[i];
        if (c == '.') {
            if (segment_start || i == n-1u) return 0;
            segment_start = 1; ++segments;
        } else {
            if (!((c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c == '-')) return 0;
            if (segment_start && c == '-') return 0;
            segment_start = 0;
        }
    }
    return !segment_start && segments >= 1;
}
int pse_app_path_is_safe(const char *path) {
    const char *p, *segment;
    if (!path || !*path || path[0] == '/' || path[0] == '\\') return 0;
    if (strchr(path, '\\') || strchr(path, ':')) return 0;
    segment = path;
    for (p=path;; ++p) {
        if (*p == '/' || *p == '\0') {
            size_t n = (size_t)(p-segment);
            if (!n || (n == 1u && segment[0] == '.') ||
                (n == 2u && segment[0] == '.' && segment[1] == '.')) return 0;
            if (*p == '\0') break;
            segment = p+1;
        }
    }
    return 1;
}
const PSE_AppRecord *pse_apps_find(const PSE_AppInventory *db, const char *id) {
    uint8_t i;
    if (!db || !id) return NULL;
    for (i=0; i<db->count && i<PSE_APP_CAPACITY; ++i)
        if (strcmp(db->records[i].id, id) == 0) return &db->records[i];
    return NULL;
}
int pse_apps_is_valid(const PSE_AppInventory *db) {
    uint8_t i, j;
    if (!db || db->count > PSE_APP_CAPACITY) return 0;
    for (i=0; i<db->count; ++i) {
        const PSE_AppRecord *r=&db->records[i];
        if (!pse_app_id_is_valid(r->id) || !r->name[0] || !r->version[0] ||
            !pse_app_path_is_safe(r->install_path) || r->enabled > 1u) return 0;
        for (j=0; j<i; ++j) if (strcmp(r->id, db->records[j].id)==0) return 0;
    }
    return 1;
}
PSE_AppResult pse_apps_add(PSE_AppInventory *db, const char *id, const char *name,
                           const char *version, const char *path) {
    PSE_AppRecord record;
    if (!db || !pse_apps_is_valid(db) || !pse_app_id_is_valid(id) ||
        !name || !*name || !version || !*version) return PSE_APP_INVALID;
    if (!pse_app_path_is_safe(path)) return PSE_APP_PATH_INVALID;
    if (pse_apps_find(db, id)) return PSE_APP_DUPLICATE;
    if (db->count >= PSE_APP_CAPACITY) return PSE_APP_FULL;
    memset(&record, 0, sizeof(record));
    if (!copy_field(record.id, sizeof(record.id), id) ||
        !copy_field(record.name, sizeof(record.name), name) ||
        !copy_field(record.version, sizeof(record.version), version) ||
        !copy_field(record.install_path, sizeof(record.install_path), path)) return PSE_APP_INVALID;
    record.enabled=1u;
    db->records[db->count++]=record;
    return PSE_APP_OK;
}
PSE_AppResult pse_apps_remove(PSE_AppInventory *db, const char *id) {
    uint8_t i;
    if (!db || !pse_apps_is_valid(db) || !id) return PSE_APP_INVALID;
    for (i=0; i<db->count; ++i) if (strcmp(db->records[i].id,id)==0) {
        uint8_t j;
        for (j=i; j+1u<db->count; ++j) db->records[j]=db->records[j+1u];
        --db->count;
        memset(&db->records[db->count],0,sizeof(db->records[db->count]));
        return PSE_APP_OK;
    }
    return PSE_APP_NOT_FOUND;
}
PSE_AppResult pse_apps_set_enabled(PSE_AppInventory *db, const char *id, int enabled) {
    uint8_t i;
    if (!db || !pse_apps_is_valid(db) || !id || (enabled != 0 && enabled != 1)) return PSE_APP_INVALID;
    for (i=0; i<db->count; ++i) if (strcmp(db->records[i].id,id)==0) {
        db->records[i].enabled=(uint8_t)enabled;
        return PSE_APP_OK;
    }
    return PSE_APP_NOT_FOUND;
}
