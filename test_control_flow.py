
from cpu import *

def test_control_flow():
    # Program: Count down from 5 to 0 using a loop
    # R0 = 5 (Counter)
    # R1 = 1 (Decrement value)
    # Loop Start (Address 6):
    #   PRINT R0
    #   JZ End (Address 18)  -- Jump if R0 is 0
    #   SUB R0, R1           -- R0 = R0 - 1
    #   JMP Loop Start       -- Jump back to start
    # End (Address 18):
    #   HALT

    # Offsets calculation:
    # 0: LOAD R0, 5    (3 bytes) -> PC=3
    # 3: LOAD R1, 1    (3 bytes) -> PC=6
    # 6: PRINT R0      (2 bytes) -> PC=8  <-- LOOP START
    # 8: JZ 18         (2 bytes) -> PC=10 (Jump to End if R0==0)
    # 10: SUB R0, R1   (3 bytes) -> PC=13
    # 13: JMP 6        (2 bytes) -> PC=15 (Jump to Loop Start)
    # 15: HALT         (1 byte)           (Ideally put HALT at 18 to match jump target)
    
    # Let's adjust slightly to make jump target valid.
    # We need to fill memory correctly.

    program = [
        OP_LOAD, 0, 5,       # 0, 1, 2
        OP_LOAD, 1, 1,       # 3, 4, 5
        OP_PRINT, 0,         # 6, 7        <-- LOOP START
        OP_JZ, 16,           # 8, 9        (Jump to 16)
        OP_SUB, 0, 1,        # 10, 11, 12
        OP_JMP, 6,           # 13, 14
        0,                   # 15 (Padding/NOP)
        OP_HALT              # 16          <-- END
    ]

    print("Running Loop Test (5 to 0)...")
    cpu = CPU()
    cpu.load_program(program)
    cpu.run()
    # cpu.dump_state()

if __name__ == "__main__":
    test_control_flow()
