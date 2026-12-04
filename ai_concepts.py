"""AI concepts."""

from datetime import datetime


def recommend_activity(current_hour: int | None = None) -> str:
    hour = datetime.now().hour if current_hour is None else current_hour

    if 5 <= hour < 11:
        category = "Morning Focus & Breakfast"
        suggestion = "Have a solid breakfast and tackle your highest-priority task."
    elif 11 <= hour < 14:
        category = "Midday Lunch & Reset"
        suggestion = "Take a lunch break and step away from your screen."
    elif 14 <= hour < 18:
        category = "Afternoon Deep Work"
        suggestion = "Work on structured problem-solving or practice coding."
    elif 18 <= hour < 22:
        category = "Evening Wind-Down"
        suggestion = "Wrap up tasks, eat dinner, and relax."
    else:
        category = "Rest & Recovery"
        suggestion = "Get some sleep so you're sharp for tomorrow."

    return f"[Rule-Based Recommendation -> {category}] {suggestion}"


def _step_activation(weighted_sum: float) -> int:
    """DL Analogy — Step Activation Function: outputs 1 if sum > 0 else 0."""
    return 1 if weighted_sum > 0 else 0


def perceptron_demo() -> str:
    weights = [0.6, 0.4]
    bias = -0.7

    print("Assistant: Perceptron Demo (2 numeric inputs -> weighted sum + bias -> 0 or 1)")
    inputs: list[float] = []
    for idx in range(1, 3):
        while True:
            raw = input(f"Enter input x{idx} (e.g., 1.0 or 0.5): ").strip()
            try:
                inputs.append(float(raw))
                break
            except ValueError:
                print("Assistant: Please enter a valid number (for example, 1 or 0.5).")

    # Forward propagation: inputs -> weights & bias -> activation -> output
    weighted_sum = (inputs[0] * weights[0]) + (inputs[1] * weights[1]) + bias
    output = _step_activation(weighted_sum)

    return (
        f"Inputs={inputs}, Weights={weights}, Bias={bias} -> "
        f"Weighted Sum={weighted_sum:.2f} -> Output={output}"
    )