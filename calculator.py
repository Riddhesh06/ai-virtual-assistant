"""calculator"""


def parse_expression(command_text: str) -> tuple[float, str, float] | None:
    """Parse '<num1> <op> <num2>' from command text; return None if invalid."""
    cleaned = command_text.strip()
    if cleaned.lower().startswith("calculate"):
        cleaned = cleaned[len("calculate"):].strip()

    # Support spacing like "12 + 8" or compact forms like "12+8"
    for op in ("+", "-", "*", "/"):
        if op in cleaned:
            parts = cleaned.split(op)
            if len(parts) == 2:
                left_str, right_str = parts[0].strip(), parts[1].strip()
                try:
                    num1 = float(left_str)
                    num2 = float(right_str)
                    return (num1, op, num2)
                except ValueError:
                    return None
    return None


def _format_number(value: float) -> str:
    """Format whole floats cleanly (e.g., 20.0 -> '20')."""
    return str(int(value)) if value.is_integer() else f"{value:.4f}".rstrip("0").rstrip(".")


def calculate(command_text: str, user_name: str = "") -> str:
    parsed = parse_expression(command_text)
    if parsed is None:
        return (
            "I couldn't read that calculation. "
            "Try something like: calculate 12 + 8"
        )

    num1, op, num2 = parsed
    prefix = f"{user_name}, " if user_name else ""

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            return "I can't divide by zero — try a different number."
        result = num1 / num2
    else:
        return "Unsupported operator. Use +, -, *, or /."

    return f"{prefix}the result is {_format_number(result)}."
