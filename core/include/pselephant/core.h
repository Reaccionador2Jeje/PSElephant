#ifndef PSELEPHANT_CORE_H
#define PSELEPHANT_CORE_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
#define PSE_CORE_API_VERSION 2u
#define PSE_MAX_CATEGORIES 16u
#define PSE_MAX_ITEMS 32u
#define PSE_APP_CAPACITY 32u
#define PSE_APP_ID_MAX 63u
#define PSE_APP_NAME_MAX 47u
#define PSE_APP_VERSION_MAX 23u
#define PSE_APP_PATH_MAX 95u
typedef struct {
    uint8_t category_count;
    uint8_t item_count[PSE_MAX_CATEGORIES];
    uint8_t category, item, detail_open, help_open;
} PSE_State;
typedef enum { PSE_ACTION_NONE=0, PSE_ACTION_CATEGORY_CHANGED, PSE_ACTION_ITEM_CHANGED, PSE_ACTION_OPENED, PSE_ACTION_CLOSED, PSE_ACTION_HELP_TOGGLED } PSE_Action;
typedef struct {
    char id[PSE_APP_ID_MAX + 1u];
    char name[PSE_APP_NAME_MAX + 1u];
    char version[PSE_APP_VERSION_MAX + 1u];
    char install_path[PSE_APP_PATH_MAX + 1u];
    uint8_t enabled;
} PSE_AppRecord;
typedef struct {
    PSE_AppRecord records[PSE_APP_CAPACITY];
    uint8_t count;
} PSE_AppInventory;
typedef enum {
    PSE_APP_OK=0, PSE_APP_INVALID, PSE_APP_FULL, PSE_APP_DUPLICATE,
    PSE_APP_NOT_FOUND, PSE_APP_PATH_INVALID
} PSE_AppResult;
void pse_state_init(PSE_State *, uint8_t, const uint8_t *);
PSE_Action pse_move_category(PSE_State *, int);
PSE_Action pse_move_item(PSE_State *, int);
PSE_Action pse_open(PSE_State *);
PSE_Action pse_back(PSE_State *);
PSE_Action pse_toggle_help(PSE_State *);
int pse_state_is_valid(const PSE_State *);
void pse_apps_init(PSE_AppInventory *);
int pse_app_id_is_valid(const char *);
int pse_app_path_is_safe(const char *);
int pse_apps_is_valid(const PSE_AppInventory *);
PSE_AppResult pse_apps_add(PSE_AppInventory *, const char *, const char *, const char *, const char *);
PSE_AppResult pse_apps_remove(PSE_AppInventory *, const char *);
PSE_AppResult pse_apps_set_enabled(PSE_AppInventory *, const char *, int);
const PSE_AppRecord *pse_apps_find(const PSE_AppInventory *, const char *);
#ifdef __cplusplus
}
#endif
#endif
