import tkinter as tk
from tkinter import messagebox
from calc import calculate


class CalculatorApp: # Class to create the calculator interface
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")

        self.create_widgets()

        
        self.root.update_idletasks()
        width = self.root.winfo_reqwidth()
        height = self.root.winfo_reqheight()
        self.root.geometry(f"{width}x{height}")
        self.root.resizable(False, False)

    def create_widgets(self): # Function to create the widgets
        tk.Label(self.root, text="First Number:").grid(row=0, column=0, padx=10, pady=5)
        self.entry_num1 = tk.Entry(self.root)
        self.entry_num1.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Second Number:").grid(row=1, column=0, padx=10, pady=5)
        self.entry_num2 = tk.Entry(self.root)
        self.entry_num2.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Operation (+, -, *, /, **):").grid(row=2, column=0, padx=10, pady=5)
        self.entry_op = tk.Entry(self.root)
        self.entry_op.grid(row=2, column=1, padx=10, pady=5)

        self.result_label = tk.Label(self.root, text="Result: ")
        self.result_label.grid(row=4, column=0, columnspan=2, pady=10)

        tk.Button(self.root, text="Calculate", command=self.calculate_result).grid(row=3, column=0, columnspan=2, pady=10)

    def calculate_result(self):
        try:
            #floats to allow more flexible calculations
            num1 = float(self.entry_num1.get())
            num2 = float(self.entry_num2.get())
            op = self.entry_op.get().strip()
            result = calculate(num1, num2, op)
            self.result_label.config(text=f"Result: {result}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()