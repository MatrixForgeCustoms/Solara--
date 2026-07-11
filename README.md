# 🌌 Solara-- Programming Language (Official Repository)

Welcome to **Solara--**, a custom, lightweight, English-based programming language environment built for beginners and advanced creators! Solara-- combines simple syntax with powerful features inspired by Python and Lua, including a full graphical app-creation engine (GUI), strict enterprise license monitoring, and a multi-file system.

Developed by **MatrixForgeCustoms** 👑

---

## 📂 Project File Structure (What is inside?)

When you download this project, your core directory contains the following official files:
*   **`solara.py`** – The main "brain" (Interpreter/Transpiler). It reads Solara code, translates it into Python/Tkinter in milliseconds, and runs it safely.
*   **`main.solara`** – The main script file where you write your custom programs and application code.
*   **`logo.ico`** – The official futuristic, neon-purple galaxy logo icon used to brand all Solara scripts in Windows.
*   **`company.lic`** – The strict enterprise activation file containing your secure validation key (`SOLARA-ENTERPRISE-2026-VALID-LICENSE-KEY-X99`).

---

## 🗂️ The 10 Official File Extensions

Solara-- features a massive ecosystem of 10 specialized file extensions. Windows recognizes all of them as executable Solara scripts:

1.  **`.solara` (Main Script):** The standard file extension for your main programs and general code execution.
2.  **`.sdl` (Solara Design Language):** Used by developers to store UI themes, window layout sizes, and hex color values.
3.  **`.dssol` (Data Storage Solara):** Your custom database file extension for storing high scores, variables, or player stats.
4.  **`.isj` (Integrated Solara Job):** Used for background automation scripts and automated system tasks.
5.  **`.ssj` (Solara System Journal):** The official system log file where errors, warnings, and compiler reports are saved.
6.  **`.injs` (Injection Safe Script):** A secure script type meant to run safe, standalone operations.
7.  **`.ssss` (Solara Simple Syntax Script):** A specialized, ultra-simplified script type designed for absolute beginners.
8.  **`.check.s` (Solara Security Check Script):** Runs pre-execution checks to verify code integrity before launching the main app.
9.  **`.sol.s.solara` (Solara Core System Script):** A protected system file extension used to load core libraries and configurations.
10. **`.solara.exec.s.dll.solara` (Solara Executor Simulation Script):** A complex, multi-punctuated simulation script type designed for advanced structural testing.

---

## 🛠️ Complete Syntax Guide (How to use it)

Here is a quick manual on how to program inside your `.solara` files:

### 1. Basic Console Commands & Variables
```solara
// Clears the screen and prints text
clear
show "Hello World! Welcome to Solara--"

// Create variables and perform mathematics
store score = 100
store next_level = score + 50
show next_level

// Ask for user keyboard input
ask username = What is your name?
show "Welcome back,"
show username

// Generate a random number (Lua Math style)
store lucky = math.random(1, 10)
show lucky
```

### 2. Advanced Logic & Functions (Lua Style)
```solara
// Define a reusable function block
def start_game()
    store guessed = "false"
    while guessed == "false" do
        ask guess = Enter a number (1-3):
        if int(guess) == 3 then
            show "JACKPOT! Correct Number."
            store guessed = "true"
        else
            show "Wrong guess! Try again."
        end
    end
end

// Execute your custom function
start_game()
```

### 3. Creating Desktop Apps (Graphical GUI Engine)
```solara
def button_action()
    Message("Success", "You built this entire app interface yourself!")
end

// Build a real Windows window (Title, Width, Height)
store my_app = Window()
my_app.title("Solara-- OS Framework")
my_app.geometry("400x200")

// Add text labels and style them
store txt = Label(my_app, text="This is not automated anymore!", font=("Arial", 12))
txt.pack(pady=10)

// Create an interactive button linked to your custom function
store btn = Button(my_app, text="Execute Selfmade Function", command=button_action, bg="lightpink")
btn.pack(pady=10)

// Start the graphical application main loop
my_app.mainloop()
```

---

## ⚙️ Windows Installation & Global Execution

To make all 10 Solara files run instantly via **double-click** directly from your Windows desktop without opening an IDE, follow these steps:

1. Open **Command Prompt (CMD) as Administrator** [google_integrated_32].
2. Register the file extensions by running these commands:
   ```cmd
   assoc .solara=SolaraScript
   assoc .sdl=SolaraScript
   assoc .dssol=SolaraScript
   assoc .isj=SolaraScript
   assoc .ssj=SolaraScript
   assoc .injs=SolaraScript
   assoc .ssss=SolaraScript
   assoc .sol.s.solara=SolaraScript
   assoc .check.s=SolaraScript
   assoc .solara.exec.s.dll.solara=SolaraScript
   ```
3. Link the extensions globally to your `solara.py` engine (replace the path with your actual location):
   ```cmd
   ftype SolaraScript=python "C:\Users\{your_folder_where_main_and_python_is_stored}\solara.py" "%1" %*
   ```
4. Set the official galaxy logo icon:
   ```cmd
   reg add "HKEY_CLASSES_ROOT\SolaraScript\DefaultIcon" /ve /t REG_SZ /d "C:\Users\{your_folder_where_main_and_python_is_stored}\logo.ico,0" /f
   ```
5. Refresh the Windows explorer icon cache:
   ```cmd
   ie4uinit.exe -show
   ```

Now, simply double-click any `.solara` file anywhere on your computer to execute your software flawlessly!

---
*Disclaimer: Solara-- is an educational software environment meant for learning compiler design, automation architectures, and UI building and the logo is an extension you can get it by me on discord: chief_sukuna.*
