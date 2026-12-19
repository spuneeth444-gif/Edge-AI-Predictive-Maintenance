
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "alert_system.h"
#include <unistd.h>
// Generated machine-learning model
void score(double *input, double *output);

// Python model class order:
// 0 = FAULT
// 1 = NORMAL
// 2 = WARNING

const char *class_names[] = {
    "FAULT",
    "NORMAL",
    "WARNING"
};

// Generate a random decimal number
double random_value(double min, double max)
{
    return min + ((double)rand() / RAND_MAX) * (max - min);
}

// Simulate machine sensor measurements
void generate_sensor_readings(double *temperature,
                              double *vibration_rms,
                              double *vibration_peak,
                              double *frequency,
                              int operating_state)
{
    if (operating_state == 0)
    {
        // Normal operating conditions
        *temperature = random_value(38, 55);
        *vibration_rms = random_value(0.15, 0.50);
        *frequency = random_value(45, 55);
    }
    else if (operating_state == 1)
    {
        // Warning operating conditions
        *temperature = random_value(55, 78);
        *vibration_rms = random_value(0.60, 1.10);
        *frequency = random_value(35, 55);
    }
    else
    {
        // Fault operating conditions
        *temperature = random_value(75, 105);
        *vibration_rms = random_value(1.20, 2.20);
        *frequency = random_value(25, 50);
    }

    // Simulate peak vibration
    *vibration_peak =
        *vibration_rms * random_value(1.4, 2.8);
}

// Run machine-learning inference
void analyse_machine(int cycle,
                     double temperature,
                     double vibration_rms,
                     double vibration_peak,
                     double frequency)
{
    double input[4] = {
        temperature,
        vibration_rms,
        vibration_peak,
        frequency
    };

    double output[3] = {0.0, 0.0, 0.0};

    score(input, output);

    int predicted_class = 0;

    for (int i = 1; i < 3; i++)
    {
        if (output[i] > output[predicted_class])
        {
            predicted_class = i;
        }
    }

    printf("Temperature: %.2f C\n", temperature);
    printf("Vibration RMS: %.3f g\n", vibration_rms);
    printf("Vibration Peak: %.3f g\n", vibration_peak);
    printf("Frequency: %.2f Hz\n", frequency);

    printf("\nPredicted machine condition: %s\n",
           class_names[predicted_class]);
    record_machine_event(
    cycle,
    class_names[predicted_class],
    temperature,
    vibration_rms,
    vibration_peak,
    frequency
);
    update_alert_state(cycle, class_names[predicted_class]);
    printf("Model scores: FAULT %.3f | NORMAL %.3f | WARNING %.3f\n",
           output[0], output[1], output[2]);

    printf("-----------------------------------------\n");
}


int main(void)
{
    srand((unsigned int)time(NULL));

    printf("EDGE AI - VIRTUAL MACHINE MONITORING\n");
    printf("Starting continuous virtual sensor simulation...\n");
    printf("Sampling interval: 2 seconds\n");
    printf("Press Ctrl + C to stop simulation.\n");
    printf("=========================================\n");

    int cycle = 1;

    while (1)
    {
        double temperature;
        double vibration_rms;
        double vibration_peak;
        double frequency;

        // Repeat four operating phases
        int operating_state;

        if (cycle % 20 < 5)
            operating_state = 0;
        else if (cycle % 20 < 10)
            operating_state = 1;
        else if (cycle % 20 < 15)
            operating_state = 2;
        else
            operating_state = 0;

        // Generate virtual sensor readings
        generate_sensor_readings(
            &temperature,
            &vibration_rms,
            &vibration_peak,
            &frequency,
            operating_state
        );

        printf("\nSENSOR CYCLE %d\n", cycle);
        printf("-----------------------------------------\n");

        // Run AI classification and alert management
        analyse_machine(
            cycle,
            temperature,
            vibration_rms,
            vibration_peak,
            frequency
        );

        cycle++;

        // Wait two seconds before next reading
        sleep(2);
    }

    return 0;
}