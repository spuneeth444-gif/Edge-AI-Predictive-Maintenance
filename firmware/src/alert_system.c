
#include <stdio.h>
#include <time.h>
#include <string.h>
#include "alert_system.h"

void record_machine_event(
    int cycle,
    const char *condition,
    double temperature,
    double vibration_rms,
    double vibration_peak,
    double frequency
)
{
    // Get current date and time
    time_t current_time = time(NULL);
    struct tm *local_time = localtime(&current_time);

    char timestamp[30];

    if (local_time != NULL)
    {
        strftime(
            timestamp,
            sizeof(timestamp),
            "%Y-%m-%d %H:%M:%S",
            local_time
        );
    }
    else
    {
        strcpy(timestamp, "TIME_UNAVAILABLE");
    }

    // Display appropriate alert
    if (strcmp(condition, "FAULT") == 0)
    {
        printf("\n!!! CRITICAL ALERT !!!\n");
        printf("Machine fault detected!\n");
    }
    else if (strcmp(condition, "WARNING") == 0)
    {
        printf("\n!! MAINTENANCE WARNING !!\n");
        printf("Abnormal machine condition detected.\n");
    }
    else
    {
        printf("\nMachine operating normally.\n");
    }

    // Open event log in append mode
    FILE *file = fopen("firmware/machine_events.csv", "a+");

    if (file == NULL)
    {
        printf("ERROR: Unable to open machine event log.\n");
        return;
    }

    // Add CSV headings if the file is empty
    fseek(file, 0, SEEK_END);

    if (ftell(file) == 0)
    {
        fprintf(
            file,
            "Timestamp,Cycle,Condition,Temperature,"
            "Vibration_RMS,Vibration_Peak,Frequency\n"
        );
    }

    // Record the machine event
    fprintf(
        file,
        "%s,%d,%s,%.2f,%.3f,%.3f,%.2f\n",
        timestamp,
        cycle,
        condition,
        temperature,
        vibration_rms,
        vibration_peak,
        frequency
    );

    fclose(file);

    printf("Event recorded successfully.\n");
}
void update_alert_state(int cycle, const char *condition)
{
    static int warning_streak = 0;
    static int fault_streak = 0;
    static int normal_streak = 0;

    static int active_alert = 0;
    // 0 = No alert
    // 1 = Warning active
    // 2 = Fault active

    // Track consecutive predictions
    if (strcmp(condition, "WARNING") == 0)
    {
        warning_streak++;
        fault_streak = 0;
        normal_streak = 0;
    }
    else if (strcmp(condition, "FAULT") == 0)
    {
        fault_streak++;
        warning_streak = 0;
        normal_streak = 0;
    }
    else
    {
        normal_streak++;
        warning_streak = 0;
        fault_streak = 0;
    }

    // Confirm a persistent fault
    if (fault_streak >= 2 && active_alert != 2)
    {
        active_alert = 2;
        printf("\n[CONFIRMED FAULT] Machine requires immediate inspection!\n");
        printf("Alert triggered at cycle %d\n", cycle);
        record_alert_history(cycle, "FAULT_ACTIVATED");
    }

    // Escalate a persistent warning
    else if (warning_streak >= 3 && active_alert == 0)
    {
        active_alert = 1;
        printf("\n[PERSISTENT WARNING] Repeated abnormal readings detected!\n");
        printf("Alert triggered at cycle %d\n", cycle);
        record_alert_history(cycle, "WARNING_ACTIVATED");
    }

    // Recover after consecutive normal predictions
    if (normal_streak >= 2 && active_alert != 0)
    {
        printf("\n[RECOVERY] Machine returned to normal conditions.\n");
        printf("Alert cleared at cycle %d\n", cycle);
        if (active_alert == 2)
        {
            record_alert_history(cycle, "FAULT_CLEARED");
       }
        else if (active_alert == 1)
      {
            record_alert_history(cycle, "WARNING_CLEARED");
      }
        active_alert = 0;
        warning_streak = 0;
        fault_streak = 0;
    }
}

void record_alert_history(int cycle, const char *event)
{
    FILE *file = fopen("firmware/alert_history.csv", "a+");

    if (file == NULL)
    {
        printf("Error: Could not open alert history file.\n");
        return;
    }

    // Add CSV header if the file is empty
    fseek(file, 0, SEEK_END);

    if (ftell(file) == 0)
    {
        fprintf(file, "Timestamp,Cycle,Alert_Event\n");
    }

    // Generate timestamp
    time_t now = time(NULL);
    struct tm *local = localtime(&now);

    char timestamp[30];

    strftime(timestamp, sizeof(timestamp),
             "%Y-%m-%d %H:%M:%S", local);

    // Record alert event
    fprintf(file, "%s,%d,%s\n", timestamp, cycle, event);

    fclose(file);
}