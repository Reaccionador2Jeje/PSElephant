#include <stdio.h>
#include <sys/process.h>
#include <sysutil/sysutil.h>

static volatile int exit_requested = 0;

static void on_system_event(u64 status, u64 param, void *userdata)
{
    (void)param;
    (void)userdata;

    if (status == SYSUTIL_EXIT_GAME) {
        exit_requested = 1;
    }
}

int main(int argc, const char *argv[])
{
    (void)argc;
    (void)argv;

    sysUtilRegisterCallback(SYSUTIL_EVENT_SLOT0, on_system_event, NULL);

    puts("PSElephant");
    puts("AtDev PlayStation 3 homebrew ecosystem");
    puts("Milestone 0.1 - runtime diagnostic");
    puts("");
    puts("PSL1GHT application started successfully.");
    puts("Press the PS button and choose Quit Game to exit.");

    while (!exit_requested) {
        sysUtilCheckCallback();
    }

    sysUtilUnregisterCallback(SYSUTIL_EVENT_SLOT0);
    sysProcessExit(0);
    return 0;
}
