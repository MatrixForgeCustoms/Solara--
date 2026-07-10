import sys
import os
import subprocess

def check_company_license():
    license_file = "company.lic"
    if not os.path.exists(license_file): return False
    try:
        with open(license_file, "r", encoding="utf-8") as f:
            return f.read().strip() == "SOLARA-ENTERPRISE-2026-VALID-LICENSE-KEY-X99"
    except: return False

def transpile_and_run(solara_file_list):
    if isinstance(solara_file_list, list) and len(solara_file_list) > 1:
        solara_file = solara_file_list[1]
    elif isinstance(solara_file_list, list) and len(solara_file_list) == 1:
        solara_file = solara_file_list[0]
    else:
        solara_file = str(solara_file_list)

    temp_py_file = "temp_solara_runtime.py"
    file_lower = solara_file.lower()
    
    if file_lower.endswith(".trj.s"): ext = ".trj.s"
    else: _, ext = os.path.splitext(file_lower)

    if ext == ".trj.s":
        print("--- [Solara-- Security Monitor] Scanning for Enterprise Credentials... ---")
        if not check_company_license():
            print("\n" + "="*65 + "\n❌ SOLARA-- CRITICAL ERROR: COMPANY LICENSE NOT FOUND\n" + "="*65 + "\n")
            input("Press ENTER to exit...")
            sys.exit(1)

    try:
        with open(solara_file, "r", encoding="utf-8") as file:
            lines = file.readlines()
        
        # KEINE fertigen App-Befehle mehr! Nur noch die rohen Grafik-Klassen,
        # die der Entwickler in seiner .solara Datei selbst steuern MUSS.
        py_code = [
            "import random, os, sys",
            "import tkinter as tk",
            "from tkinter import messagebox",
            "class LuaTable:",
            "    def __init__(self): self.data = []",
            "    def insert(self, value): self.data.append(value)",
            "    def __str__(self): return str(self.data)",
            "class LuaMath:",
            "    def random(self, a, b): return random.randint(a, b)",
            "math = LuaMath()",
            "table = LuaTable()",
            "# Rohe Grafik-Objekt-Schnittstellen für den Entwickler:",
            "Window = tk.Tk",
            "Label = tk.Label",
            "Button = tk.Button",
            "Message = messagebox.showinfo",
            ""
        ]
        indent_level = 0
        
        for code_line in lines:
            line = code_line.strip()
            
            if not line or line.startswith("//"):
                py_code.append("    " * indent_level + line.replace("//", "#"))
                continue
                
            if line == "end":
                indent_level = max(0, indent_level - 1)
                continue

            current_indent = "    " * indent_level

            if line.startswith("def "):
                py_code.append(f"{current_indent}{line}:")
                indent_level += 1
                continue
            elif line.startswith("if "):
                py_code.append(f"{current_indent}{line.replace(' then', '')}:")
                indent_level += 1
                continue
            elif line.startswith("elif "):
                py_code.append("    " * (indent_level - 1) + f"{line.replace(' then', '')}:")
                continue
            elif line == "else":
                py_code.append("    " * (indent_level - 1) + "else:")
                continue
            elif line.startswith("while "):
                py_code.append(f"{current_indent}{line.replace(' do', '')}:")
                indent_level += 1
                continue
            elif line.startswith("loop "):
                times = line.replace("loop ", "").strip()
                py_code.append(f"{current_indent}for _ in range({times}):")
                indent_level += 1
                continue
            elif line.startswith("show "):
                py_code.append(f"{current_indent}print({line.replace('show ', '').strip()})")
            elif line.startswith("ask "):
                parts = line.replace("ask ", "").split("=")
                if len(parts) == 2:
                    py_code.append(f'{current_indent}{parts[0].strip()} = input("{parts[1].strip()} ")')
            elif line == "clear":
                py_code.append(f"{current_indent}os.system('cls' if os.name == 'nt' else 'clear')")
            elif line == "pause":
                py_code.append(f'{current_indent}input("\\n[Program Paused] Press ENTER to exit...")')
            elif line.startswith("store "):
                parts = line.replace("store ", "").split("=")
                if len(parts) == 2:
                    py_code.append(f"{current_indent}{parts[0].strip()} = {parts[1].strip()}")
            else:
                # Ermöglicht dem Entwickler, rohe Windows-Grafik-Objekte selbst zu steuern
                py_code.append(current_indent + line)

        with open(temp_py_file, "w", encoding="utf-8") as temp_file:
            temp_file.write("\n".join(py_code))
            
        subprocess.run([sys.executable, temp_py_file])
        if os.path.exists(temp_py_file):
            os.remove(temp_py_file)

    except Exception as e:
        print(f"Solara-- Runtime Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1: transpile_and_run(sys.argv)
    else: print("Please use: python solara.py [filename]")
