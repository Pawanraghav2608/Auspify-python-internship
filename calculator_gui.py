import tkinter as tk


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("320x420")
        self.root.resizable(False, False)

        self.expression = ""
        self.just_evaluated = False

        # Step 1: Design the calculator interface
        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Arial", 22),
            justify="right",
            bd=8,
            relief=tk.RIDGE,
            state="readonly",
        )
        display.pack(fill=tk.BOTH, padx=10, pady=12, ipady=10)

        buttons_frame = tk.Frame(root)
        buttons_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=(0, 10))

        buttons = [
            ["C", "⌫", "/", "*"],
            ["7", "8", "9", "-"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "="],
            ["0", "", ".", ""],
        ]

        for row_idx, row in enumerate(buttons):
            buttons_frame.rowconfigure(row_idx, weight=1)
            for col_idx, label in enumerate(row):
                buttons_frame.columnconfigure(col_idx, weight=1)
                if not label:
                    continue

                btn = tk.Button(
                    buttons_frame,
                    text=label,
                    font=("Arial", 16),
                    command=lambda val=label: self.on_button_click(val),
                )
                if label == "0":
                    btn.grid(row=4, column=0, columnspan=2, sticky="nsew", padx=3, pady=3)
                elif label == ".":
                    btn.grid(row=4, column=2, columnspan=1, sticky="nsew", padx=3, pady=3)
                elif label == "=":
                    btn.grid(row=3, column=3, rowspan=2, sticky="nsew", padx=3, pady=3)
                else:
                    btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=3, pady=3)

    # Step 4: Display results dynamically
    def update_display(self, text: str) -> None:
        self.display_var.set(text if text else "0")

    def on_button_click(self, char: str) -> None:
        if char == "C":
            self.expression = ""
            self.just_evaluated = False
            self.update_display("0")
            return

        if char == "⌫":
            if self.just_evaluated:
                self.expression = ""
                self.just_evaluated = False
            else:
                self.expression = self.expression[:-1]
            self.update_display(self.expression)
            return

        if char == "=":
            self.calculate_result()
            return

        operators = {"+", "-", "*", "/"}

        # If starting fresh after an evaluation
        if self.just_evaluated:
            if char in operators:
                self.just_evaluated = False
            else:
                self.expression = ""
                self.just_evaluated = False

        # Step 3: Handle invalid inputs (e.g., starting with * or /, consecutive operators)
        if char in operators:
            if not self.expression and char != "-":
                self.update_display("Error: Invalid Input")
                self.expression = ""
                return
            if self.expression and self.expression[-1] in operators:
                self.expression = self.expression[:-1] + char
                self.update_display(self.expression)
                return

        if char == ".":
            current_token = ""
            for ch in reversed(self.expression):
                if ch in operators:
                    break
                current_token += ch
            if "." in current_token:
                return

        self.expression += char
        self.update_display(self.expression)

    def calculate_result(self) -> None:
        if not self.expression:
            self.update_display("0")
            return

        # Step 3: Handle invalid trailing operators, division by zero, and bad expressions
        if self.expression[-1] in {"+", "-", "*", "/", "."}:
            self.update_display("Error: Invalid Input")
            self.expression = ""
            self.just_evaluated = True
            return

        try:
            # Safe token evaluation supporting +, -, *, / and parentheses/decimals
            result = self._safe_eval(self.expression)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            elif isinstance(result, float):
                result = round(result, 8)
            self.expression = str(result)
            self.just_evaluated = True
            self.update_display(self.expression)
        except ZeroDivisionError:
            self.update_display("Error: Div by Zero")
            self.expression = ""
            self.just_evaluated = True
        except Exception:
            self.update_display("Error: Invalid Input")
            self.expression = ""
            self.just_evaluated = True

    @staticmethod
    def _safe_eval(expr: str) -> float:
        """Evaluate basic arithmetic expressions without raw eval()."""
        tokens: list[str] = []
        num_buf = ""

        for idx, ch in enumerate(expr):
            if ch.isdigit() or ch == ".":
                num_buf += ch
            elif ch in {"+", "-", "*", "/"}:
                # Handle unary minus at start or right after an operator
                if ch == "-" and (idx == 0 or expr[idx - 1] in {"+", "-", "*", "/"}):
                    num_buf += ch
                else:
                    if num_buf:
                        tokens.append(num_buf)
                        num_buf = ""
                    tokens.append(ch)
            else:
                raise ValueError("Invalid character")

        if num_buf:
            tokens.append(num_buf)

        if not tokens:
            raise ValueError("Empty expression")

        # First pass: * and /
        pass1: list[str | float] = []
        i = 0
        while i < len(tokens):
            tok = tokens[i]
            if tok in {"*", "/"}:
                left = float(pass1.pop())
                right = float(tokens[i + 1])
                if tok == "*":
                    pass1.append(left * right)
                else:
                    if right == 0:
                        raise ZeroDivisionError
                    pass1.append(left / right)
                i += 2
            else:
                pass1.append(tok)
                i += 1

        # Second pass: + and -
        total = float(pass1[0])
        j = 1
        while j < len(pass1):
            op = pass1[j]
            val = float(pass1[j + 1])
            if op == "+":
                total += val
            elif op == "-":
                total -= val
            j += 2

        return total


def main() -> None:
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()