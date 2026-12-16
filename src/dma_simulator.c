#include <stdio.h>
#include <stdint.h>

#define MEMORY_SIZE 10

uint32_t source_memory[MEMORY_SIZE];
uint32_t destination_memory[MEMORY_SIZE];

void dma_transfer(int size) {

    if (size > MEMORY_SIZE || size <= 0) {
        printf("Invalid DMA transfer size\n");
        return;
    }

    for (int i = 0; i < size; i++) {
        destination_memory[i] = source_memory[i];
    }

    printf("DMA Transfer Completed Successfully\n");
}

int main() {

    printf("DMA Simulation Started\n");

    for (int i = 0; i < MEMORY_SIZE; i++) {
        source_memory[i] = (i + 1) * 10;
    }

    dma_transfer(MEMORY_SIZE);

    for (int i = 0; i < MEMORY_SIZE; i++) {
        printf("Destination[%d] = %u\n",
               i, destination_memory[i]);
    }

    return 0;
}

