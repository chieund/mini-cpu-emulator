
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from cpu import *
from assembler import *
import threading
import time

class CPU_GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini-CPU Emulator")
        self.root.geometry("1000x600")
        
        self.cpu = CPU()
        self.assembler = Assembler()
        self.is_running = False
        
        # --- Layout ---
        # Left: Editor
        # Center: Controls & Registers
        # Right: Memory View
        
        self.paned_window = tk.PanedWindow(root, orient=tk.HORIZONTAL)
        self.paned_window.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # --- Left Panel: Source Code ---
        self.left_frame = ttk.Frame(self.paned_window)
        self.paned_window.add(self.left_frame)
        
        ttk.Label(self.left_frame, text="Assembly Source Code").pack(anchor=tk.W)
        self.editor = scrolledtext.ScrolledText(self.left_frame, width=30, height=30)
        self.editor.pack(fill=tk.BOTH, expand=True)
        
        # Default Program
        default_code = """# Simple Counter
LOAD R0, 0
LOAD R1, 1

LOOP:
    ADD R0, R1    # R0 = R0 + 1
    PRINT R0
    STR R0, 50    # Store R0 to Address 50
    JMP LOOP
    HALT
"""
        self.editor.insert(tk.END, default_code)

        # --- Middle Panel: Controls & Registers ---
        self.mid_frame = ttk.Frame(self.paned_window)
        self.paned_window.add(self.mid_frame)
        
        # Controls
        ctrl_frame = ttk.LabelFrame(self.mid_frame, text="Controls")
        ctrl_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(ctrl_frame, text="Load / Reset", command=self.load_program).pack(fill=tk.X, pady=2)
        ttk.Button(ctrl_frame, text="Step", command=self.step_cpu).pack(fill=tk.X, pady=2)
        ttk.Button(ctrl_frame, text="Run", command=self.run_cpu).pack(fill=tk.X, pady=2)
        ttk.Button(ctrl_frame, text="Stop", command=self.stop_cpu).pack(fill=tk.X, pady=2)
        
        # CPU State
        state_frame = ttk.LabelFrame(self.mid_frame, text="CPU State")
        state_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.lbl_pc = ttk.Label(state_frame, text="PC: 0", font=("Consolas", 12, "bold"))
        self.lbl_pc.pack(anchor=tk.W, pady=2)
        
        self.reg_labels = []
        for i in range(4):
            lbl = ttk.Label(state_frame, text=f"R{i}: 0", font=("Consolas", 11))
            lbl.pack(anchor=tk.W, pady=1)
            self.reg_labels.append(lbl)
            
        # Console Output
        ttk.Label(self.mid_frame, text="Console Output").pack(anchor=tk.W, pady=(10,0))
        self.console = scrolledtext.ScrolledText(self.mid_frame, width=30, height=10, state='disabled', bg='black', fg='lime')
        self.console.pack(fill=tk.BOTH, expand=True)

        # --- Right Panel: Memory View ---
        self.right_frame = ttk.Frame(self.paned_window)
        self.paned_window.add(self.right_frame)
        
        ttk.Label(self.right_frame, text="RAM (First 64 Bytes)").pack(anchor=tk.W)
        self.mem_text = tk.Text(self.right_frame, width=30, height=30, font=("Consolas", 10))
        self.mem_text.pack(fill=tk.BOTH, expand=True)
        
        self.update_ui()

    def log(self, msg):
        self.console.config(state='normal')
        self.console.insert(tk.END, msg + "\n")
        self.console.see(tk.END)
        self.console.config(state='disabled')

    def update_ui(self):
        # Update PC
        self.lbl_pc.config(text=f"PC: {self.cpu.pc}")
        
        # Update Registers
        for i, val in enumerate(self.cpu.registers):
            self.reg_labels[i].config(text=f"R{i}: {val:03d} (0x{val:02X})")
            
        # Update Memory View (Show first 64 bytes nicely)
        self.mem_text.delete(1.0, tk.END)
        lines = []
        for row in range(0, 64, 8): # Show 8 rows of 8 bytes
            chunk = self.cpu.memory[row:row+8]
            hex_vals = " ".join(f"{b:02X}" for b in chunk)
            lines.append(f"{row:02X}: {hex_vals}")
        
        self.mem_text.insert(tk.END, "\n".join(lines))
        
        # Highlight PC in Memory if possible
        # (Advanced: Tagging current instruction)

    def load_program(self):
        source = self.editor.get("1.0", tk.END)
        try:
            machine_code = self.assembler.assemble(source)
            if not machine_code:
                self.log("Assembler Error: Empty or Invalid code.")
                return
            
            self.cpu = CPU() # Reset CPU
            self.cpu.load_program(machine_code)
            self.cpu.running = True # Ready to run
            self.update_ui()
            self.log("Program Loaded & Reset.")
        except Exception as e:
            self.log(f"Error: {e}")

    def step_cpu(self):
        if not self.cpu.running:
            self.log("CPU Halted.")
            return

        # Redirect print inside CPU to our console (Mocking)
        # For now, let's just intercept PRINT opcode manually or modify CPU class?
        # A better way: Modify decode_execute to return output or use a callback.
        # But for Step 1, let's just run it.
        
        # Capture stdout? No, too complex.
        # Let's override the print function in CPU? 
        # Easier: Modifying CPU to accept an output callback.
        
        # Let's do a quick hack: Check the instruction before executing.
        opcode = self.cpu.memory[self.cpu.pc]
        if opcode == OP_PRINT:
            reg_idx = self.cpu.memory[self.cpu.pc + 1]
            if 0 <= reg_idx < 4:
                val = self.cpu.registers[reg_idx]
                self.log(f"OUTPUT: {val}")

        # Execute
        op = self.cpu.fetch()
        if op is not None:
             self.cpu.decode_execute(op)
        else:
             self.cpu.running = False
             self.log("End of Memory.")

        self.update_ui()

    def run_worker(self):
        while self.is_running and self.cpu.running:
            time.sleep(0.1) # Slow down to see animation
            
            # Must update UI in main thread (or just trigger step)
            # Safe way in Tkinter is using event loop or after()
            # But here we are in a thread.
            pass
        
            # Actually, using root.after is better for single-threaded UI updates
            
    def run_cpu_step(self):
        if self.is_running and self.cpu.running:
            self.step_cpu()
            self.root.after(100, self.run_cpu_step) # 100ms delay
        else:
            self.is_running = False

    def run_cpu(self):
        if not self.is_running:
            self.is_running = True
            self.run_cpu_step()

    def stop_cpu(self):
        self.is_running = False
        self.log("Stopped.")

if __name__ == "__main__":
    root = tk.Tk()
    app = CPU_GUI(root)
    root.mainloop()
