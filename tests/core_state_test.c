#include "pselephant/core.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
    const uint8_t counts[]={2,3,6}; PSE_State s;
    pse_state_init(&s,3,counts); assert(pse_state_is_valid(&s));
    assert(pse_move_item(&s,-1)==PSE_ACTION_ITEM_CHANGED && s.item==1);
    assert(pse_move_category(&s,1)==PSE_ACTION_CATEGORY_CHANGED && s.category==1 && s.item==1);
    assert(pse_open(&s)==PSE_ACTION_OPENED);
    assert(pse_move_item(&s,1)==PSE_ACTION_NONE);
    assert(pse_back(&s)==PSE_ACTION_CLOSED && !s.detail_open);
    assert(pse_toggle_help(&s)==PSE_ACTION_HELP_TOGGLED && s.help_open);
    assert(pse_back(&s)==PSE_ACTION_CLOSED && !s.help_open);
    assert(pse_move_category(&s,-1)==PSE_ACTION_CATEGORY_CHANGED && s.category==0);
    puts("OK: shared navigation state"); return 0;
}
