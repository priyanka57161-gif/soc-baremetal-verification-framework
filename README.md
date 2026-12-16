
# SoC Bare-Metal Verification Framework

## Project Overview
A software-based SoC verification simulation framework developed using C and Python. It demonstrates register operations, DMA transfers, interrupt handling, and SoC boot sequence validation.

## Features
- SoC Register Read/Write Simulation
- DMA Transfer Simulation
- Interrupt Controller Simulation
- SoC Boot Sequence Simulation
- Python Automated Verification Tests
- GitHub Actions Continuous Integration

## Technologies
- C Programming
- Python
- GCC Compiler
- Unit Testing
- GitHub Actions
- Git and GitHub

## Project Structure

src/
- soc_simulator.c
- dma_simulator.c
- interrupt_simulator.c
- boot_simulator.c

tests/
- test_registers.py
- test_dma.py
- test_interrupts.py
- test_boot.py

.github/workflows/
- ci.yml

## How to Run

Compile a C module:

gcc src/soc_simulator.c -o soc_simulator

Run:

./soc_simulator

Run automated tests:

python3 -m unittest discover -s tests -v

## Verification
Automated tests validate simulator outputs for register operations, DMA transfers, interrupt handling, and boot sequence execution.

## Disclaimer
This project is a software-based simulation for learning and demonstrating SoC verification concepts. It does not perform actual RTL, FPGA, or silicon verification.
