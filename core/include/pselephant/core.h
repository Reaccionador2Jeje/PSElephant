#ifndef PSELEPHANT_CORE_H
#define PSELEPHANT_CORE_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
#define PSE_CORE_API_VERSION 1u
#define PSE_MAX_CATEGORIES 16u
#define PSE_MAX_ITEMS 32u
typedef struct {
    uint8_t category_count;
    uint8_t item_count[PSE_MAX_CATEGORIES];
    uint8_t category, item, detail_open, help_open;
} PSE_State;
typedef enum { PSE_ACTION_NONE=0, PSE_ACTION_CATEGORY_CHANGED, PSE_ACTION_ITEM_CHANGED, PSE_ACTION_OPENED, PSE_ACTION_CLOSED, PSE_ACTION_HELP_TOGGLED } PSE_Action;
void pse_state_init(PSE_State *, uint8_t, const uint8_t *);
PSE_Action pse_move_category(PSE_State *, int);
PSE_Action pse_move_item(PSE_State *, int);
PSE_Action pse_open(PSE_State *);
PSE_Action pse_back(PSE_State *);
PSE_Action pse_toggle_help(PSE_State *);
int pse_state_is_valid(const PSE_State *);
#ifdef __cplusplus
}
#endif
#endif
