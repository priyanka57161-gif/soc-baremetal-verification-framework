#include <stdio.h>
#include <stdint.h>

#define REGISTER_COUNT 16

uint32_t registers[REGISTER_COUNT];

void write_register(int address, uint32_t value) {
    if (address >= 0 && address < REGISTER_COUNT) {
        registers[address] = value;
        printf("Register[%d] = %u\n", address, value);
    }
}

uint32_t read_register(int address) {
    if (address >= 0 && address < REGISTER_COUNT) {
        return registers[address];
    }

    return 0;
}

int main() {
    printf("SoC Register Simulation Started\n");

    write_register(0, 100);
    write_register(1, 200);

    printf("Read Register 0: %u\n", read_register(0));
    printf("Read Register 1: %u\n", read_register(1));

    return 0;
}
