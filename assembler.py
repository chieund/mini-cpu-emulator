
import sys
from cpu import *

class Assembler:
    def __init__(self):
        self.labels = {}
        # Mapping Instructions to Opcode and Argument Count
        self.instruction_map = {
            "LOAD":  (OP_LOAD, 2),  # LOAD R, Val
            "ADD":   (OP_ADD, 2),   # ADD R1, R2
            "SUB":   (OP_SUB, 2),   # SUB R1, R2
            "STR":   (OP_STR, 2),   # STR R, Addr
            "LDR":   (OP_LDR, 2),   # LDR R, Addr
            "JMP":   (OP_JMP, 1),   # JMP Addr
            "JZ":    (OP_JZ, 1),    # JZ Addr
            "PRINT": (OP_PRINT, 1), # PRINT R
            "HALT":  (OP_HALT, 0)   # HALT
        }

    def assemble(self, source_code):
        """Assembles source code string into a list of integers (machine code)."""
        lines = source_code.strip().split('\n')
        pass1_lines = []
        
        # Pass 1: Identify Labels and clean lines
        pc = 0
        for line in lines:
            line = line.split('#')[0].strip() # Remove comments
            if not line:
                continue
            
            # Check for label
            if ':' in line:
                parts = line.split(':')
                label_name = parts[0].strip()
                self.labels[label_name] = pc
                
                # If there is instruction after label, process it
                if len(parts) > 1 and parts[1].strip():
                    line = parts[1].strip()
                else:
                    continue # Just a label line
            
            pass1_lines.append(line)
            
            # Estimate instruction size
            parts = line.replace(',', ' ').split()
            cmd = parts[0].upper()
            if cmd in self.instruction_map:
                opcode, arg_count = self.instruction_map[cmd]
                # Instruction size = 1 (opcode) + number of args
                pc += 1 + arg_count
            else:
                print(f"Error: Unknown command {cmd}")
                return []

        # Pass 2: Generate Code
        machine_code = []
        
        for line in pass1_lines:
            parts = line.replace(',', ' ').split()
            cmd = parts[0].upper()
            
            if cmd not in self.instruction_map:
                continue 
                
            opcode, arg_count = self.instruction_map[cmd]
            machine_code.append(opcode)
            
            args = parts[1:]
            
            # Filter empty strings from split
            args = [a for a in args if a]
            
            if len(args) != arg_count:
                print(f"Error: {cmd} expects {arg_count} args, got {len(args)} in '{line}'")
                return []
            
            for arg in args:
                arg = arg.strip()
                # Check for Register (e.g., R0, R1)
                if arg.upper().startswith('R') and arg[1:].isdigit():
                    machine_code.append(int(arg[1:]))
                # Check for Label
                elif arg in self.labels:
                    machine_code.append(self.labels[arg])
                # Check for Immediate Value (int)
                elif arg.isdigit():
                    machine_code.append(int(arg))
                else:
                     print(f"Error: Invalid argument '{arg}' in '{line}'")
                     return []

        return machine_code

if __name__ == "__main__":
    # Test Assembler
    asm = Assembler()
    source = """
    # Count down from 5
    LOAD R0, 5     # R0 = 5
    LOAD R1, 1     # R1 = 1
    
    START:
        PRINT R0
        JZ END     # If R0 == 0, Jump to END
        SUB R0, R1 # R0 = R0 - 1
        JMP START  # Jump back to START
        
    END:
        HALT
    """
    
    print("Assembling...")
    try:
        code = asm.assemble(source)
        print(f"Machine Code: {code}")
        print("Running...")
        
        cpu = CPU()
        cpu.load_program(code)
        cpu.run()
    except Exception as e:
        print(f"Assembler Error: {e}")
