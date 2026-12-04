"""Virtual AI assistant."""

from ai_concepts import perceptron_demo, recommend_activity
from calculator import calculate
from content import get_random_fact, get_random_joke, get_random_quote
from datetime_utils import get_current_date, get_current_time
from game import play_guessing_game
from greeting import build_greeting, get_user_name, personalize
from help_menu import get_help_text


def route_command(command: str, user_name: str) -> tuple[str, bool]:
    text = command.strip().lower()

    if not text:
        return ("Please type a command, or type 'help' to see what I can do.", False)

    if text in {"exit", "quit", "bye", "goodbye"}:
        return (f"Goodbye, {user_name}! Have a great day.", True)

    if text == "help" or "help" in text.split():
        return (get_help_text(), False)

    if "time" in text:
        return (get_current_time(), False)

    if "date" in text or "day" in text:
        return (get_current_date(), False)

    if text.startswith("calculate") or any(op in text for op in (" + ", " - ", " * ", " / ")):
        return (calculate(command, user_name), False)

    if "joke" in text:
        return (get_random_joke(), False)

    if "quote" in text or "motivate" in text:
        return (get_random_quote(), False)

    if "fact" in text:
        return (get_random_fact(), False)

    if "game" in text or "guess" in text:
        return (play_guessing_game(user_name), False)

    if "recommend" in text or "activity" in text:
        return (recommend_activity(), False)

    if "perceptron" in text or "neuron" in text:
        return (perceptron_demo(), False)

    if text in {"hi", "hello", "hey"} or text.startswith("hi ") or text.startswith("hello "):
        return (personalize(user_name, "Hello again! How can I help you?"), False)

    return (
        f"I'm not sure I understood that, {user_name} — type 'help' to see what I can do.",
        False,
    )


def run_assistant() -> None:
    print("===========================================")
    print("        MINI ALEXA - VIRTUAL ASSISTANT")
    print("===========================================")

    user_name = get_user_name()
    print(f"Assistant: {build_greeting(user_name)}")

    while True:
        user_input = input(f"{user_name}: ")
        response, should_exit = route_command(user_input, user_name)
        print(f"Assistant: {response}")
        if should_exit:
            break


if __name__ == "__main__":
    try:
        run_assistant()
    except KeyboardInterrupt:
        print("\nAssistant: Session interrupted. Goodbye!")