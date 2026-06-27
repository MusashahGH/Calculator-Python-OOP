from abc import ABC, abstractmethod
import tkinter as tk # GUI interface

class Operation(ABC):
    def __init__(self):
        self.num1 = 0.0
        self.num2 = 0.0
    def set_values(self, a, b):
        self.num1 = a
        self.num2 = b
    @abstractmethod
    def calculate(self): pass

class Addition(Operation):
    def calculate(self): return str(self.num1 + self.num2)
class Subtraction(Operation):
    def calculate(self): return str(self.num1 - self.num2)
class Multiplication(Operation):
    def calculate(self): return str(self.num1 * self.num2)
class Division(Operation):
    def calculate(self):
        if self.num2 != 0: return str(self.num1 / self.num2)
        return "Error"
class Modulus(Operation):
    def calculate(self):
        if int(self.num2) != 0: return str(int(self.num1) % int(self.num2))
        return "Error"

OPERATIONS = {"+": Addition, "-": Subtraction, "*": Multiplication, "/": Division, "%": Modulus}

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.resizable(False, False)
        self.root.configure(bg="#202020")
        self.current = "0"
        self.operand = None
        self.operator = None
        self.op_symbol = None
        self.new_input = False

        # Expression label (shows "2 + 5 =")
        self.expr_var = tk.StringVar(value="")
        tk.Label(root, textvariable=self.expr_var, bg="#202020", fg="#888888",
                 font=("Consolas", 14), anchor="e", padx=16
                 ).pack(fill="x", pady=(14, 0))

        # Main display
        self.disp_var = tk.StringVar(value="0")
        self.disp_label = tk.Label(root, textvariable=self.disp_var, bg="#202020", fg="white",
                 font=("Consolas", 38, "bold"), anchor="e", padx=16, pady=4)
        self.disp_label.pack(fill="x")

        # Divider
        tk.Frame(root, bg="#333333", height=1).pack(fill="x", padx=0, pady=4)

        # Button grid
        frame = tk.Frame(root, bg="#202020")
        frame.pack(padx=10, pady=10)

        layout = [
            ["%",  "CE", "C",  "⌫"],
            ["7",  "8",  "9",  "÷"],
            ["4",  "5",  "6",  "×"],
            ["1",  "2",  "3",  "−"],
            ["+/-","0",  ".",  "+"],
            ["",   "",   "",   "="],
        ]

        for r, row in enumerate(layout):
            for c, label in enumerate(row):
                if label == "": continue
                if label == "=":
                    bg, fg = "#0078D4", "white"
                elif label in ("÷","×","−","+"):
                    bg, fg = "#2d2d2d", "white"
                elif label in ("%","CE","C","⌫"):
                    bg, fg = "#2d2d2d", "#60cdff"
                else:
                    bg, fg = "#2d2d2d", "white"

                tk.Button(frame, text=label, font=("Consolas", 16, "bold"),
                          bg=bg, fg=fg, activebackground="#3a3a3a", activeforeground=fg,
                          relief="flat", bd=0, width=5, height=2, cursor="hand2",
                          command=lambda l=label: self.click(l)
                          ).grid(row=r, column=c, padx=3, pady=3)

        self.root.bind("<Key>", self.keypress)

    def click(self, label):
        if label.isdigit() or label == ".": self.input_digit(label)
        elif label in ("÷","×","−","+"): self.set_op({"÷":"/","×":"*","−":"-","+":"+"}[label], label)
        elif label == "%": self.set_op("%", "%")
        elif label == "=":  self.calculate()
        elif label == "C":  self.clear()
        elif label == "CE": self.current = "0"; self.disp_var.set("0")
        elif label == "⌫": self.backspace()
        elif label == "+/-": self.negate()

    def keypress(self, e):
        k = e.char
        if k.isdigit() or k == ".": self.input_digit(k)
        elif k == "+": self.set_op("+", "+")
        elif k == "-": self.set_op("-", "−")
        elif k == "*": self.set_op("*", "×")
        elif k == "/": self.set_op("/", "÷")
        elif k == "%": self.set_op("%", "%")
        elif k in ("\r","\n"): self.calculate()
        elif e.keysym == "Escape": self.clear()
        elif e.keysym == "BackSpace": self.backspace()

    def input_digit(self, d):
        if self.new_input: self.current = ""; self.new_input = False
        if d == "." and "." in self.current: return
        self.current = d if (self.current == "0" and d != ".") else self.current + d
        self.expr_var.set(f"{self.fmt(self.operand)} {self.op_symbol}" if self.operand is not None else "")
        self.auto_font(self.current)
        self.disp_var.set(self.current)

    def set_op(self, op, sym):
        self.operand = float(self.current)
        self.operator = op
        self.op_symbol = sym
        self.expr_var.set(f"{self.fmt(self.operand)} {sym}")
        self.new_input = True

    def calculate(self):
        if not self.operator or self.operand is None: return
        op = OPERATIONS[self.operator]()
        op.set_values(self.operand, float(self.current))
        result = op.calculate()
        self.expr_var.set(f"{self.fmt(self.operand)} {self.op_symbol} {self.current} =")
        try:
            r = float(result)
            self.current = str(int(r)) if r == int(r) else result
        except: self.current = result
        self.auto_font(self.current)
        self.disp_var.set(self.current)

    def clear(self):
        self.current = "0"; self.operator = None
        self.operand = None; self.new_input = False
        self.expr_var.set(""); self.disp_var.set("0")

    def backspace(self):
        if self.new_input: return
        self.current = self.current[:-1] or "0"
        self.auto_font(self.current)
        self.disp_var.set(self.current)

    def negate(self):
        try:
            v = -float(self.current)
            self.current = str(int(v)) if v == int(v) else str(v)
            self.auto_font(self.current)
            self.disp_var.set(self.current)
        except: pass

    def auto_font(self, text):
        n = len(str(text))
        size = 38 if n <= 9 else 26 if n <= 13 else 18
        self.disp_label.config(font=("Consolas", size, "bold"))

    def fmt(self, v):
        if v is None: return ""
        return str(int(v)) if float(v) == int(float(v)) else str(v)

root = tk.Tk()
root.geometry("340x560")
CalculatorApp(root)
root.mainloop()