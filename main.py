import tkinter as tk
from tkinter import ttk

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("300x400") 
        self.root.resizable(False, False) 
        self.current_expression = ""
        self.input_text = tk.StringVar()
        self.input_text.set("0") 
        self._apply_styles()
        self._create_display_frame()
        self._create_button_frame()

    def _apply_styles(self):
        """Configures the look and feel of the application using ttk themes and styles."""
        style = ttk.Style()
        style.theme_use('clam') 
        style.configure('TEntry', font=('Arial', 24), foreground='#333333', fieldbackground='#f0f0f0', borderwidth=0)
        style.configure('TButton', font=('Arial', 14, 'bold'), borderwidth=1, relief='flat', foreground='#333333', padding=10)
        style.map('TButton', background=[('active', '#cccccc')])
        style.configure('Operator.TButton', background='#ff9500', foreground='white')
        style.map('Operator.TButton', background=[('active', '#e68a00')])
        style.configure('Special.TButton', background='#a6a6a6', foreground='white')
        style.map('Special.TButton', background=[('active', '#999999')])

    def _create_display_frame(self):
        """Creates the top frame that holds the output display."""
        display_frame = ttk.Frame(self.root)
        display_frame.pack(expand=True, fill="both")
        display = ttk.Entry(display_frame, textvariable=self.input_text, style='TEntry', justify='right', state='readonly')
        display.pack(expand=True, fill="both", padx=10, pady=10)
        

    def _create_button_frame(self):
        """Creates the bottom frame to hold all the calculator buttons."""
        button_frame = ttk.Frame(self.root)
        button_frame.pack(expand=True, fill="both")
        buttons = [
            ('C', 0, 0, 'Special.TButton'), ('/', 0, 3, 'Operator.TButton'),
            ('7', 1, 0, 'TButton'), ('8', 1, 1, 'TButton'), ('9', 1, 2, 'TButton'), ('*', 1, 3, 'Operator.TButton'),
            ('4', 2, 0, 'TButton'), ('5', 2, 1, 'TButton'), ('6', 2, 2, 'TButton'), ('-', 2, 3, 'Operator.TButton'),
            ('1', 3, 0, 'TButton'), ('2', 3, 1, 'TButton'), ('3', 3, 2, 'TButton'), ('+', 3, 3, 'Operator.TButton'),
            ('0', 4, 0, 'TButton'), ('.', 4, 2, 'TButton'), ('=', 4, 3, 'Special.TButton') 
        ]
        
        for i in range(4):
            button_frame.grid_columnconfigure(i, weight=1)
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for (text, row, col, style_name) in buttons:
            if text == '0':
                button = ttk.Button(button_frame, text=text, style=style_name, 
                                    command=lambda t=text: self.button_press(t))
                button.grid(row=row, column=col, columnspan=2, sticky="nsew", padx=1, pady=1)
            elif text == '=':
                button = ttk.Button(button_frame, text=text, style=style_name, 
                                    command=self.calculate_result)
                button.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)
            elif text == 'C':
                button = ttk.Button(button_frame, text=text, style=style_name, 
                                    command=self.clear_all)
                button.grid(row=row, column=col, columnspan=3, sticky="nsew", padx=1, pady=1) 
            else:
                button = ttk.Button(button_frame, text=text, style=style_name, 
                                    command=lambda t=text: self.button_press(t))
                button.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)


    def button_press(self, text):
        """Handles button clicks, updating the expression string."""
        if self.current_expression == "0" and text.isdigit():
            self.current_expression = ""
        if text in ('/', '*', '+', '-') and (self.current_expression == "" or self.current_expression.endswith(('/', '*', '+', '-'))):
            return
        self.current_expression += str(text)
        self.input_text.set(self.current_expression)

    def clear_all(self):
        """Clears the entire expression and resets the display."""
        self.current_expression = ""
        self.input_text.set("0")

    def calculate_result(self):
        """Evaluates the current expression and displays the result."""
        try:
            result = str(eval(self.current_expression))
            if result.endswith(".0"):
                result = result[:-2]
            self.input_text.set(result)
            self.current_expression = result 
            
        except ZeroDivisionError:
            self.input_text.set("Error: Div by Zero")
            self.current_expression = ""
        except:
            self.input_text.set("Error")
            self.current_expression = ""


if __name__ == '__main__':
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()