#include "pselephant/core.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(void) {
    const uint8_t counts[]={2,3,6}; PSE_State s;
    PSE_AppInventory apps;
    const PSE_AppRecord *app;
    pse_state_init(&s,3,counts); assert(pse_state_is_valid(&s));
    assert(pse_move_item(&s,-1)==PSE_ACTION_ITEM_CHANGED && s.item==1);
    assert(pse_move_category(&s,1)==PSE_ACTION_CATEGORY_CHANGED && s.category==1 && s.item==1);
    assert(pse_open(&s)==PSE_ACTION_OPENED);
    assert(pse_move_item(&s,1)==PSE_ACTION_NONE);
    assert(pse_back(&s)==PSE_ACTION_CLOSED && !s.detail_open);
    assert(pse_toggle_help(&s)==PSE_ACTION_HELP_TOGGLED && s.help_open);
    assert(pse_back(&s)==PSE_ACTION_CLOSED && !s.help_open);
    assert(pse_move_category(&s,-1)==PSE_ACTION_CATEGORY_CHANGED && s.category==0);

    pse_apps_init(&apps);
    assert(pse_apps_is_valid(&apps));
    assert(pse_app_id_is_valid("org.atdev.hello"));
    assert(!pse_app_id_is_valid("org..bad"));
    assert(!pse_app_id_is_valid("Org.atdev.app"));
    assert(pse_app_path_is_safe("dev_hdd0/game/PSE000001/USRDIR"));
    assert(!pse_app_path_is_safe("../outside"));
    assert(!pse_app_path_is_safe("/dev_hdd0/app"));
    assert(!pse_app_path_is_safe("apps//broken"));
    assert(pse_apps_add(&apps,"org.atdev.hello","Hello AtDev","1.0.0","dev_hdd0/game/HELLO/USRDIR")==PSE_APP_OK);
    assert(pse_apps_add(&apps,"org.atdev.hello","Duplicate","1.0.0","apps/hello")==PSE_APP_DUPLICATE);
    assert(apps.count==1 && pse_apps_is_valid(&apps));
    app=pse_apps_find(&apps,"org.atdev.hello");
    assert(app && strcmp(app->name,"Hello AtDev")==0 && app->enabled);
    assert(pse_apps_set_enabled(&apps,"org.atdev.hello",0)==PSE_APP_OK);
    assert(!pse_apps_find(&apps,"org.atdev.hello")->enabled);
    assert(pse_apps_remove(&apps,"org.atdev.hello")==PSE_APP_OK);
    assert(apps.count==0 && pse_apps_is_valid(&apps));
    assert(pse_apps_remove(&apps,"org.atdev.missing")==PSE_APP_NOT_FOUND);
    puts("OK: navigation and bounded application inventory");
    return 0;
}
