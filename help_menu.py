"""Help menu"""

COMMANDS = [
    ("time", "show current time"),
    ("date", "show today's date"),
    ("calculate", "do basic math (e.g., calculate 12 + 8)"),
    ("joke", "tell a random joke"),
    ("quote", "share a motivational quote"),
    ("fact", "share an interesting fact"),
    ("game", "play the number guessing game"),
    ("recommend", "suggest an activity based on time of day (AI rule demo)"),
    ("perceptron", "run a simplified single-neuron calculation (DL demo)"),
    ("help", "list all supported commands"),
    ("exit", "quit the assistant"),
]


def get_help_text() -> str:
    lines = ["Available commands:"]
    for cmd, desc in COMMANDS:
        lines.append(f"  - {cmd:<12} {desc}")
    return "\n".join(lines)