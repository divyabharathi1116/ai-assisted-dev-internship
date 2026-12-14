# Program Flowchart for `calc.py`

This Mermaid flowchart represents the exact execution flow of [`calc.py`](calc.py) from [programiz/Calculator](https://github.com/programiz/Calculator). Every branch corresponds to an existing method, event binding, or control structure in the source code.

```mermaid
flowchart TD
    A["Start: __name__ == '__main__'"] --> B["Create Calculator() instance (__init__)"]
    B --> C["Configure 375x667 window, empty expressions, frames, labels, grid buttons, and bind_keys()"]
    C --> D["Call calc.run() -> self.window.mainloop()"]
    D --> E{"Wait for user event or window close"}

    E -- "Close window" --> Z["Exit program"]

    E -- "Digit 0-9 or '.' (click or key)" --> F["add_to_expression(value)"]
    F --> F1["Append str(value) to current_expression"]
    F1 --> F2["update_label(): show current_expression[:11]"]
    F2 --> E

    E -- "Operator +, -, *, / (click or key)" --> G["append_operator(operator)"]
    G --> G1["Append operator to current_expression, add to total_expression, clear current_expression"]
    G1 --> G2["update_total_label() and update_label()"]
    G2 --> E

    E -- "Click 'C'" --> H["clear()"]
    H --> H1["Reset current_expression and total_expression to ''"]
    H1 --> H2["update_label() and update_total_label()"]
    H2 --> E

    E -- "Click 'x²'" --> I["square()"]
    I --> I1["current_expression = str(eval(f'{current_expression}**2'))"]
    I1 --> I2["update_label()"]
    I2 --> E

    E -- "Click '√x'" --> J["sqrt()"]
    J --> J1["current_expression = str(eval(f'{current_expression}**0.5'))"]
    J1 --> J2["update_label()"]
    J2 --> E

    E -- "Click '=' or press Enter" --> K["evaluate()"]
    K --> K1["Append current_expression to total_expression and call update_total_label()"]
    K1 --> K2{"try: eval(total_expression)"}
    K2 -- "Success" --> K3["current_expression = str(result) and total_expression = ''"]
    K2 -- "Exception raised" --> K4["current_expression = 'Error'"]
    K3 --> K5["finally: update_label()"]
    K4 --> K5
    K5 --> E
```

