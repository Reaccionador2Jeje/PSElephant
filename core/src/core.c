#include "pselephant/core.h"
#include <stddef.h>
#include <string.h>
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
