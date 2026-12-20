#include <stdio.h>
#include <string.h>
#include <sys/process.h>
#include <sysutil/sysutil.h>
#include <io/pad.h>
#include <tiny3d.h>
#include "pselephant/core.h"
#include "generated_games.h"
#include "generated_store.h"

#define SCREEN_W 848.0f
#define SCREEN_H 512.0f
#define CATEGORY_COUNT 7
#define MENU_COUNT PSE_MAX_ITEMS

static volatile int exit_requested = 0;
static PSE_State app_state;
#define selected_category app_state.category
#define selected_item app_state.item
#define detail_view app_state.detail_open
#define help_visible app_state.help_open
static const uint8_t menu_item_counts[CATEGORY_COUNT] = { 6, PSE_STORE_COUNT, PS3_GAME_COUNT, 6, PSE_SOURCE_COUNT, 6, 6 };

static const char *categories[CATEGORY_COUNT] = {
    "HOME", "STORE", "PS3 GAMES", "APPS", "SOURCES", "SYSTEM", "SETTINGS"
};

static const char *items[CATEGORY_COUNT][PSE_MAX_ITEMS] = {
    {"Welcome", "Quick status", "What's new", "About", "Help", "Project status"},
    {"Store Hub", "Official catalog", "Installed apps", "Store policy", "Package tools", "About Store"},
    {ps3_game_titles[0], ps3_game_titles[1], ps3_game_titles[2], ps3_game_titles[3], ps3_game_titles[4], ps3_game_titles[5]},
    {"Application list", "Package verifier", "Homebrew info", "Build information", "App manager", "About apps"},
    {"Registered stores", "Add a source", "Compatibility", "Source policy", "Source status", "About sources"},
    {"Runtime status", "Console information", "Diagnostics", "Safety", "Firmware info", "About system"},
    {"Interface", "Controller", "Network", "About PSElephant", "Credits", "Version"}
};

static const char *descriptions[CATEGORY_COUNT][PSE_MAX_ITEMS] = {
    {
        "Welcome to the PSElephant homebrew environment.",
        "The application is running. Hardware details are not yet queried.",
        "PSElephant XMB interface milestone 0.2.",
        "An independent AtDev homebrew project for PS3.",
        "Use the D-pad, X to open, O to return, Triangle for help.",
        "XMB navigation and PS3 Games browsing are being integrated."
    },
    {
        "Browse the unified PSElephant store hub.",
        "Browse authorized homebrew package metadata.",
        "Installed application inventory is not implemented yet.",
        "Only homebrew and content authorized for distribution may be imported.",
        "Package metadata and integrity tools are available on the host.",
        "PSElephant homebrew store."
    },
    {
        ps3_game_descriptions[0],
        ps3_game_descriptions[1],
        ps3_game_descriptions[2],
        ps3_game_descriptions[3],
        ps3_game_descriptions[4],
        ps3_game_descriptions[5]
    },
    {
        "A homebrew application browser is planned for this section.",
        "Check package metadata and hashes with the host-side tools.",
        "PSElephant does not enable homebrew on stock retail firmware.",
        "This build is compiled with the PSL1GHT development SDK.",
        "Native application inventory and launch are not implemented.",
        "Browse authorized homebrew applications only."
    },
    {
        "Review known third-party store integrations and their status.",
        "Adding external sources is not available in this build.",
        "External stores may require a separate HEN or CFW environment.",
        "Only authorized homebrew and freely distributable content is supported.",
        "Source connectivity has not been implemented in this build.",
        "Review source requirements before using an integration."
    },
    {
        "Runtime: PSElephant is executing as a homebrew application.",
        "Model and firmware identification are not implemented in this build.",
        "Basic application status. No firmware modifications are performed.",
        "PSElephant does not contain exploits or firmware patches.",
        "No firmware bypass or security modification is performed.",
        "System information is limited in this milestone."
    },
    {
        "XMB-style interface. Display settings are not configurable yet.",
        "Use the D-pad, X to open, O to go back, and Triangle for help.",
        "Network access is not implemented in this build.",
        "PSElephant - AtDev. Version 0.2.0.",
        "AtDev homebrew project.",
        "PSElephant XMB milestone 0.2."
    }
};

static const char *current_item_name(void)
{
    if (selected_category == 1) return pse_store_names[selected_item];
    if (selected_category == 4) return pse_source_names[selected_item];
    return items[selected_category][selected_item];
}

static const char *current_item_description(void)
{
    if (selected_category == 1) return pse_store_descriptions[selected_item];
    if (selected_category == 4) return pse_source_descriptions[selected_item];
    return descriptions[selected_category][selected_item];
}

/* Compact 5x7 bitmap alphabet: A-Z, 0-9, space, period, colon, dash, slash,
   question mark and exclamation mark. Each row uses the low five bits. */
static const unsigned char glyphs[][7] = {
    {14,17,17,31,17,17,17}, {30,17,17,30,17,17,30},
    {14,17,16,16,16,17,14}, {30,17,17,17,17,17,30},
    {31,16,16,30,16,16,31}, {31,16,16,30,16,16,16},
    {14,17,16,23,17,17,15}, {17,17,17,31,17,17,17},
    {14,4,4,4,4,4,14}, {7,2,2,2,18,18,12},
    {17,18,20,24,20,18,17}, {16,16,16,16,16,16,31},
    {17,27,21,21,17,17,17}, {17,25,21,19,17,17,17},
    {14,17,17,17,17,17,14}, {30,17,17,30,16,16,16},
    {14,17,17,17,21,18,13}, {30,17,17,30,20,18,17},
    {15,16,16,14,1,1,30}, {31,4,4,4,4,4,4},
    {17,17,17,17,17,17,14}, {17,17,17,17,17,10,4},
    {17,17,17,21,21,21,10}, {17,17,10,4,10,17,17},
    {17,17,10,4,4,4,4}, {31,1,2,4,8,16,31},
    {14,17,19,21,25,17,14}, {4,12,4,4,4,4,14},
    {14,17,1,2,4,8,31}, {30,1,1,14,1,1,30},
    {2,6,10,18,31,2,2}, {31,16,16,30,1,1,30},
    {14,16,16,30,17,17,14}, {31,1,2,4,8,8,8},
    {14,17,17,14,17,17,14}, {14,17,17,15,1,1,14},
    {0,0,0,0,0,0,0}, {0,0,0,0,0,12,12},
    {0,4,4,0,4,4,0}, {0,0,0,31,0,0,0},
    {1,2,4,8,16,0,0}, {14,17,1,2,4,0,4},
    {4,4,4,4,4,0,4}
};

enum { GLYPH_SPACE = 36, GLYPH_DOT, GLYPH_COLON, GLYPH_DASH, GLYPH_SLASH,
       GLYPH_QUESTION, GLYPH_BANG };

static int glyph_index(char c)
{
    if (c >= 'A' && c <= 'Z') return c - 'A';
    if (c >= 'a' && c <= 'z') return c - 'a';
    if (c >= '0' && c <= '9') return 26 + c - '0';
    switch (c) {
        case ' ': return GLYPH_SPACE;
        case '.': return GLYPH_DOT;
        case ':': return GLYPH_COLON;
        case '-': return GLYPH_DASH;
        case '/': return GLYPH_SLASH;
        case '?': return GLYPH_QUESTION;
        case '!': return GLYPH_BANG;
        default: return GLYPH_SPACE;
    }
}

static void draw_rect(float x, float y, float w, float h, unsigned int color)
{
    tiny3d_SetPolygon(TINY3D_QUADS);
    tiny3d_VertexPos(x, y, 10.0f);
    tiny3d_VertexColor(color);
    tiny3d_VertexPos(x + w, y, 10.0f);
    tiny3d_VertexPos(x + w, y + h, 10.0f);
    tiny3d_VertexPos(x, y + h, 10.0f);
    tiny3d_End();
}

static void draw_text(float x, float y, const char *text, float scale,
                      unsigned int color)
{
    float origin_x = x;
    while (*text) {
        char c = *text++;
        if (c == '\n') {
            x = origin_x;
            y += 9.0f * scale;
            continue;
        }
        {
            int index = glyph_index(c);
            int row, col;
            for (row = 0; row < 7; row++) {
                col = 0;
                while (col < 5) {
                    int start;
                    while (col < 5 && !(glyphs[index][row] & (1 << (4 - col)))) col++;
                    start = col;
                    while (col < 5 && (glyphs[index][row] & (1 << (4 - col)))) col++;
                    if (col > start) {
                        draw_rect(x + start * scale, y + row * scale,
                                  (col - start) * scale - 0.25f,
                                  scale - 0.25f, color);
                    }
                }
            }
        }
        x += 6.0f * scale;
    }
}

static void draw_background(void)
{
    int i;
    draw_rect(0, 0, SCREEN_W, SCREEN_H, 0x07111fff);
    draw_rect(0, 0, SCREEN_W, 58, 0x0c1d35ff);
    draw_rect(0, 58, SCREEN_W, 2, 0x21a5eaff);
    draw_rect(0, 485, SCREEN_W, 27, 0x050b14ff);
    for (i = 0; i < 8; i++) {
        draw_rect(0, 90.0f + i * 48.0f, SCREEN_W, 1, 0x10243aff);
    }
    draw_rect(0, 0, 7, SCREEN_H, 0x168bd0ff);
}

static void draw_header(void)
{
    int i;
    draw_text(28, 19, "PSELEPHANT", 2.0f, 0xffffffff);
    draw_text(280, 23, "ENABLE PSELEPHANT  /  HOME BREW", 1.0f, 0x9db9d3ff);

    for (i = 0; i < CATEGORY_COUNT; i++) {
        float x = 20.0f + i * 117.0f;
        unsigned int color = (i == selected_category) ? 0xffffffff : 0x8da8c2ff;
        if (i == selected_category) {
            draw_rect(x - 5, 78, 112, 35, 0x123b5fff);
            draw_rect(x - 5, 110, 112, 3, 0x26b7ffff);
        }
        draw_text(x, 91, categories[i], 1.05f, color);
    }
}

static void draw_menu(void)
{
    int i;
    draw_text(35, 139, categories[selected_category], 1.5f, 0x53c5ffff);
    draw_rect(28, 160, 250, 1, 0x2c5577ff);

    for (i = 0; i < app_state.item_count[selected_category]; i++) {
        float y = 174.0f + i * 43.0f;
        if (i == selected_item) {
            draw_rect(25, y - 7, 255, 34, 0x17466aff);
            draw_rect(25, y - 7, 4, 34, 0x31c4ffff);
        }
        draw_text(43, y + 3,\n                  selected_category == 1 ? pse_store_names[i] :
                  selected_category == 4 ? pse_source_names[i] : items[selected_category][i], 1.12f,
                  i == selected_item ? 0xffffffff : 0xa9bfd4ff);
    }
}

static void draw_content(void)
{
    draw_rect(306, 139, 510, 294, 0x0c1a2bff);
    draw_rect(306, 139, 510, 3, 0x1c8fc8ff);
    draw_text(334, 164, current_item_name(), 2.0f,
              0xffffffff);
    draw_text(334, 202, selected_category == 2 ? "PS3 GAME INFORMATION" :
              selected_category == 1 ? "OFFICIAL HOME BREW CATALOG" :\n              selected_category == 4 ? "REGISTERED STORE SOURCES" :\n              "PSELEPHANT XMB INTERFACE", 1.0f, 0x56c4f4ff);
    draw_rect(334, 225, 440, 1, 0x24425fff);

    if (detail_view) {
        draw_text(334, 250, "SECTION OPEN", 1.35f, 0x8ee0ffff);
        draw_text(334, 282, current_item_description(),
                  1.0f, 0xd3e1eeff);
        if (selected_category == 2) {
            draw_text(334, 330, "COMMERCIAL GAME - NO FILE INCLUDED", 0.9f, 0xf0c878ff);
            draw_text(334, 352, "CHECK YOUR OWN GAME EDITION", 0.9f, 0x9db9d3ff);
        } else if (selected_category == 1) {
            draw_text(334, 330, pse_store_status[selected_item], 0.9f, 0xf0c878ff);
            draw_text(334, 352, "STORE IS READ ONLY IN THIS BUILD", 0.9f, 0x9db9d3ff);
        } else if (selected_category == 4) {
            draw_text(334, 330, "SOURCE POLICY STATUS", 0.9f, 0x9db9d3ff);
            draw_text(334, 352, "NO EXTERNAL REQUESTS IN THIS BUILD", 0.9f, 0x9db9d3ff);
        }
        draw_text(334, 365, "PRESS CIRCLE TO RETURN", 1.0f, 0x9db9d3ff);
    } else {
        draw_text(334, 255, current_item_description(),
                  1.0f, 0xd3e1eeff);
        draw_text(334, 320, "X  OPEN SECTION", 1.0f, 0x8ee0ffff);
        draw_text(334, 345, "TRIANGLE  HELP", 1.0f, 0x8ee0ffff);
    }

    draw_text(28, 463, "FAT / SLIM / SUPER SLIM TARGET - NOT YET HARDWARE VERIFIED",
              0.85f, 0x7e9ab5ff);

    if (help_visible) {
        draw_rect(205, 185, 438, 160, 0x102b45ff);
        draw_rect(205, 185, 438, 3, 0x36c5ffff);
        draw_text(230, 207, "CONTROLLER HELP", 1.5f, 0xffffffff);
        draw_text(230, 244, "D PAD  MOVE", 1.1f, 0xc5d9eaff);
        draw_text(230, 269, "X  OPEN     CIRCLE  BACK", 1.1f, 0xc5d9eaff);
        draw_text(230, 294, "TRIANGLE  CLOSE HELP", 1.1f, 0xc5d9eaff);
        draw_text(230, 319, "PS BUTTON  SYSTEM MENU", 1.1f, 0xc5d9eaff);
    }
}

static void on_system_event(u64 status, u64 param, void *userdata)
{
    (void)param;
    (void)userdata;
    if (status == SYSUTIL_EXIT_GAME) exit_requested = 1;
}

static void handle_input(const padData *pad, unsigned int previous,
                         unsigned int *current)
{
    unsigned int now = 0;
    if (pad->BTN_LEFT) now |= 1u << 0;
    if (pad->BTN_RIGHT) now |= 1u << 1;
    if (pad->BTN_UP) now |= 1u << 2;
    if (pad->BTN_DOWN) now |= 1u << 3;
    if (pad->BTN_CROSS) now |= 1u << 4;
    if (pad->BTN_CIRCLE) now |= 1u << 5;
    if (pad->BTN_TRIANGLE) now |= 1u << 6;

    if ((now & (1u << 0)) && !(previous & (1u << 0))) {
        if (detail_view) detail_view = 0;
        else pse_move_category(&app_state, -1);
    }
    if ((now & (1u << 1)) && !(previous & (1u << 1))) {
        if (detail_view) detail_view = 0;
        else pse_move_category(&app_state, 1);
    }
    if ((now & (1u << 2)) && !(previous & (1u << 2))) {
        if (!detail_view) pse_move_item(&app_state, -1);
    }
    if ((now & (1u << 3)) && !(previous & (1u << 3))) {
        if (!detail_view) pse_move_item(&app_state, 1);
    }
    if ((now & (1u << 4)) && !(previous & (1u << 4))) {
        if (help_visible) help_visible = 0;
        else pse_open(&app_state);
    }
    if ((now & (1u << 5)) && !(previous & (1u << 5))) {
        if (help_visible) help_visible = 0;
        else pse_back(&app_state);
    }
    if ((now & (1u << 6)) && !(previous & (1u << 6))) {
        pse_toggle_help(&app_state);
    }
    *current = now;
}

int main(int argc, const char *argv[])
{
    padInfo padinfo;
    padData paddata;
    unsigned int previous_buttons = 0;
    unsigned int current_buttons = 0;

    (void)argc;
    (void)argv;

    if (tiny3d_Init(1024 * 1024) != TINY3D_OK) {
        return 1;
    }

    pse_state_init(&app_state, CATEGORY_COUNT, menu_item_counts);
    ioPadInit(7);
    sysUtilRegisterCallback(SYSUTIL_EVENT_SLOT0, on_system_event, NULL);

    while (!exit_requested) {
        memset(&padinfo, 0, sizeof(padinfo));
        if (ioPadGetInfo(&padinfo) == 0 && padinfo.status[0]) {
            if (ioPadGetData(0, &paddata) == 0) {
                handle_input(&paddata, previous_buttons, &current_buttons);
                previous_buttons = current_buttons;
            }
        }

        tiny3d_Clear(0x07111fff, TINY3D_CLEAR_ALL);
        tiny3d_Project2D();
        draw_background();
        draw_header();
        draw_menu();
        draw_content();
        tiny3d_Flip();
        sysUtilCheckCallback();
    }

    sysUtilUnregisterCallback(SYSUTIL_EVENT_SLOT0);
    ioPadEnd();
    tiny3d_Exit();
    sysProcessExit(0);
    return 0;
}
