
import sys

# Instruction Set - Opcodes
# We use a simple integer representation for opcodes
OP_LOAD  = 1  # LOAD R, Val: Load immediate value into Register (R = Val)
OP_ADD   = 2  # ADD R1, R2: R1 = R1 + R2
OP_SUB   = 3  # SUB R1, R2: R1 = R1 - R2
OP_STR   = 4  # STR R, Addr: Store Register R to Memory Address
OP_LDR   = 5  # LDR R, Addr: Load from Memory Address to Register R
OP_JMP   = 6  # JMP Addr: PC = Addr
OP_JZ    = 7  # JZ Addr: If Zero Flag is set (or R0 == 0), PC = Addr
OP_PRINT = 8  # PRINT R: Print value of Register R
OP_HALT  = 9  # HALT: Stop execution

class CPU:
    def __init__(self):
        # 256 Bytes of RAM
        self.memory = [0] * 256
        
        # 4 General Purpose Registers: R0, R1, R2, R3
        self.registers = [0] * 4
        
        # Program Counter
        self.pc = 0
        
        # Running State
        self.running = False

    def load_program(self, program):
        """Loads a program (list of integers) into memory starting at address 0."""
        if len(program) > 256:
            print("Error: Program too large for memory!")
            return
            
        for i, byte in enumerate(program):
            self.memory[i] = byte
        print(f"Program loaded. {len(program)} bytes.")

    def fetch(self):
        """Fetch the next instruction (opcode) from memory."""
        if self.pc >= 256:
            self.running = False
            return None
        
        opcode = self.memory[self.pc]
        self.pc += 1
        return opcode

    def decode_execute(self, opcode):
        """Decode the opcode and execute the instruction."""
        
        if opcode == OP_HALT:
            self.running = False
            print("HALT execution.")
            return

        elif opcode == OP_LOAD: 
            # Format: LOAD R, Val (3 bytes: [Opcode] [Reg Index] [Value])
            reg_idx = self.memory[self.pc]
            self.pc += 1
            value = self.memory[self.pc]
            self.pc += 1
            
            if 0 <= reg_idx < 4:
                self.registers[reg_idx] = value
                # print(f"LOAD R{reg_idx}, {value}")
            else:
                print(f"Error: Invalid Register Index {reg_idx}")

        elif opcode == OP_ADD:
            # Format: ADD R1, R2 (3 bytes: [Opcode] [R1 Index] [R2 Index])
            # R1 = R1 + R2
            r1_idx = self.memory[self.pc]
            self.pc += 1
            r2_idx = self.memory[self.pc]
            self.pc += 1
            
            if 0 <= r1_idx < 4 and 0 <= r2_idx < 4:
                self.registers[r1_idx] += self.registers[r2_idx]
                # Handle overflow for 8-bit (0-255)
                self.registers[r1_idx] &= 0xFF 
                # print(f"ADD R{r1_idx}, R{r2_idx} -> Result: {self.registers[r1_idx]}")
            else:
                print(f"Error: Invalid Register Index")

        elif opcode == OP_SUB:
             # Format: SUB R1, R2
            r1_idx = self.memory[self.pc]
            self.pc += 1
            r2_idx = self.memory[self.pc]
            self.pc += 1
            
            if 0 <= r1_idx < 4 and 0 <= r2_idx < 4:
                self.registers[r1_idx] -= self.registers[r2_idx]
                 # Handle underflow for 8-bit
                self.registers[r1_idx] &= 0xFF
                # print(f"SUB R{r1_idx}, R{r2_idx} -> Result: {self.registers[r1_idx]}")
            else:
                print(f"Error: Invalid Register Index")

        elif opcode == OP_STR:
            # Format: STR R, Addr (3 bytes: [Opcode] [Reg Index] [Mem Address])
            reg_idx = self.memory[self.pc]
            self.pc += 1
            addr = self.memory[self.pc]
            self.pc += 1
            
            if 0 <= reg_idx < 4:
                val = self.registers[reg_idx]
                if 0 <= addr < 256:
                    self.memory[addr] = val
                    # print(f"STR R{reg_idx} -> [{addr}] = {val}")
                else:
                    print(f"Error: Invalid Memory Address {addr}")
            else:
                 print(f"Error: Invalid Register Index {reg_idx}")

        elif opcode == OP_LDR:
             # Format: LDR R, Addr (3 bytes: [Opcode] [Reg Index] [Mem Address])
            reg_idx = self.memory[self.pc]
            self.pc += 1
            addr = self.memory[self.pc]
            self.pc += 1
            
            if 0 <= reg_idx < 4:
                if 0 <= addr < 256:
                    val = self.memory[addr]
                    self.registers[reg_idx] = val
                    # print(f"LDR R{reg_idx} <- [{addr}] = {val}")
                else:
                    print(f"Error: Invalid Memory Address {addr}")
            else:
                 print(f"Error: Invalid Register Index {reg_idx}")

        elif opcode == OP_JMP:
            # Format: JMP Addr (2 bytes: [Opcode] [Target Address])
            target_addr = self.memory[self.pc]
            self.pc += 1
            
            if 0 <= target_addr < 256:
                self.pc = target_addr
                # print(f"JMP -> {target_addr}")
            else:
                print(f"Error: Invalid Jump Address {target_addr}")

        elif opcode == OP_JZ:
            # Format: JZ Addr (2 bytes: [Opcode] [Target Address])
            # Jump if Register R0 is Zero (implied) or maybe check last op?
            # Let's simplify: Jump if R0 == 0
            target_addr = self.memory[self.pc]
            self.pc += 1
            
            if self.registers[0] == 0:
                if 0 <= target_addr < 256:
                    self.pc = target_addr
                    # print(f"JZ -> {target_addr} (R0 is 0)")
                else:
                    print(f"Error: Invalid Jump Address {target_addr}")
            else:
                pass # print(f"JZ ignored (R0 != 0)")

        elif opcode == OP_PRINT:
            # Format: PRINT R (2 bytes: [Opcode] [Reg Index])
            reg_idx = self.memory[self.pc]
            self.pc += 1
            
            if 0 <= reg_idx < 4:
                print(f"OUTPUT: {self.registers[reg_idx]}")
            else:
                print(f"Error: Invalid Register Index {reg_idx}")

        else:
            print(f"Unknown Opcode: {opcode} at PC={self.pc-1}")
            self.running = False


    def run(self):
        """Main execution loop."""
        self.running = True
        self.pc = 0 # Reset PC to start
        
        while self.running:
            opcode = self.fetch()
            if opcode is not None:
                self.decode_execute(opcode)
            else:
                self.running = False

    def dump_state(self):
        """Debug helper to print CPU state."""
        print("-" * 20)
        print(f"PC: {self.pc}")
        print(f"Registers: {self.registers}")
        print("-" * 20)

if __name__ == "__main__":
    # Simple test program if run directly
    # Program: 
    # LOAD R0, 10
    # LOAD R1, 20
    # ADD R0, R1
    # PRINT R0
    # HALT
    
    program = [
        OP_LOAD, 0, 10,
        OP_LOAD, 1, 20,
        OP_ADD, 0, 1,
        OP_PRINT, 0,
        OP_HALT
    ]
    
    cpu = CPU()
    cpu.load_program(program)
    cpu.run()
    cpu.dump_state()
