#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main() {
    printf("[OS Task Scheduler] Starting IoT Sensor Data Collection Task...\n");
    
    float theoretical_voltage = 5.0;
    float actual_reading = 0.0;

    actual_reading = theoretical_voltage * 0.5;
    
    printf("[LOG] Sensor Reading: %.2fV (Expected: %.2fV)\n", actual_reading, theoretical_voltage);
    
    if(actual_reading != theoretical_voltage) {
        fprintf(stderr, "[ERROR] Calibration mismatch detected in C driver! Task aborted.\n");
        return 1;
    }

    printf("[LOG] Task completed successfully.\n");
    return 0;
}