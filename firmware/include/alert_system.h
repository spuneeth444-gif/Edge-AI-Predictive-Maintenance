
#ifndef ALERT_SYSTEM_H
#define ALERT_SYSTEM_H

void record_machine_event(
    int cycle,
    const char *condition,
    double temperature,
    double vibration_rms,
    double vibration_peak,
    double frequency
);
void update_alert_state(int cycle, const char *condition);
void record_alert_history(int cycle, const char *event);
#endif
