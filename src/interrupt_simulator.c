#include <stdio.h>

#define MAX_INTERRUPTS 8

int interrupt_status[MAX_INTERRUPTS];

void trigger_interrupt(int interrupt_id) {
    if (interrupt_id >= 0 && interrupt_id < MAX_INTERRUPTS) {
        interrupt_status[interrupt_id] = 1;
        printf("Interrupt %d Triggered\n", interrupt_id);
    } else {
        printf("Invalid Interrupt ID\n");
    }
}

void handle_interrupt(int interrupt_id) {
    if (interrupt_id >= 0 && interrupt_id < MAX_INTERRUPTS) {
        if (interrupt_status[interrupt_id] == 1) {
            printf("Interrupt %d Handled Successfully\n", interrupt_id);
            interrupt_status[interrupt_id] = 0;
        } else {
            printf("No Pending Interrupt\n");
        }
    }
}

int main() {
    printf("Interrupt Controller Simulation Started\n");

    trigger_interrupt(2);
    handle_interrupt(2);

    return 0;
}
