#include <stdio.h>

void initialize_cpu() {
    printf("CPU Initialization Completed\n");
}

void initialize_memory() {
    printf("Memory Initialization Completed\n");
}

void initialize_peripherals() {
    printf("Peripheral Initialization Completed\n");
}

void load_firmware() {
    printf("Firmware Loaded Successfully\n");
}

int main() {

    printf("SoC Boot Sequence Started\n");

    initialize_cpu();
    initialize_memory();
    initialize_peripherals();
    load_firmware();

    printf("SoC Boot Sequence Completed Successfully\n");

    return 0;
}

