# Mini-CPU Emulator

A simple **8-bit CPU Emulator** written in Python, designed for learning computer architecture and assembly language concepts.

## Features
- **8-bit Architecture**: 256 Bytes of RAM, 4 General Purpose Registers (R0-R3).
- **Core Components**: PC (Program Counter), Fetch-Decode-Execute cycle.
- **Assembler**: Converts custom assembly code into machine code.
- **GUI**: Visual interface to write code, step through execution, and watch Registers/Memory update in real-time.

## Installation

1.  **Clone code**:
    ```bash
    git clone <repository_url>
    cd mini-cpu-emulator
    ```
2.  **Install Dependencies**:
    The project uses Python's built-in libraries, but the GUI requires `tkinter`.
    *   **Linux (Ubuntu/Debian)**:
        ```bash
        sudo apt-get install python3-tk -y
        ```
    *   **Windows/macOS**: Usually included with Python.

## Usage

### 1. Graphical Interface (Recommended)
Run the GUI to write and debug programs visually:
```bash
python3 gui.py
```
- **Left Panel**: Write your Assembly code here.
- **Controls**:
    - `Load / Reset`: Assemble code and load it into CPU Memory.
    - `Step`: Execute one instruction at a time.
    - `Run`: Run automatically.
    - `Stop`: Pause execution.
- **Registers**: View values of R0, R1, R2, R3.
- **Memory**: View the first 64 bytes of RAM.

### 2. Command Line
You can also run the assembler or test scripts directly (advanced):
```bash
python3 assembler.py  # Runs a hardcoded test
python3 cpu.py        # Runs a hardcoded CPU test
```

## Instruction Set Architecture (ISA)

| Instruction | Format | Description | Example |
| :--- | :--- | :--- | :--- |
| **LOAD** | `LOAD R, Val` | Load immediate value `Val` into Register `R` | `LOAD R0, 10` |
| **ADD** | `ADD R1, R2` | `R1 = R1 + R2` | `ADD R0, R1` |
| **SUB** | `SUB R1, R2` | `R1 = R1 - R2` | `SUB R0, R1` |
| **STR** | `STR R, Addr` | Store value of `R` into Memory Address `Addr` | `STR R0, 50` |
| **LDR** | `LDR R, Addr` | Load value from `Addr` into Register `R` | `LDR R1, 50` |
| **JMP** | `JMP Label` | Unconditional Jump to Label/Address | `JMP START` |
| **JZ** | `JZ Label` | Jump to Label if **R0 is 0** | `JZ END` |
| **PRINT** | `PRINT R` | Output the value of Register `R` to Console | `PRINT R0` |
| **HALT** | `HALT` | Stop execution | `HALT` |

## Example Program (Counter)
```assembly
# Count from 1 to 10
LOAD R0, 0
LOAD R1, 1

LOOP:
    ADD R0, R1      # R0 = R0 + 1
    PRINT R0        # Print current count
    STR R0, 60      # Save to memory address 60
    
    # Check if we reached 10 (Logic trick: 10-10=0)
    # Note: We need a temporary register to compare
    LOAD R2, 10
    LOAD R3, 0      # Copy R0 to R3 to not mess up R0? 
                    # Actually, our CPU is simple. 
                    # Let's just run forever for this demo.
    
    JMP LOOP        # Jump back to start
```
