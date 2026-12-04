"""Greeting a user."""


def get_user_name() -> str:
    while True:
        name = input("Assistant: Hi! I'm Mini Alexa. What's your name? ").strip()
        if name:
            return name
        print("Assistant: Please type your name so I know what to call you.")


def build_greeting(user_name: str) -> str:
    return (
        f"Nice to meet you, {user_name}! "
        "Type 'help' to see what I can do."
    )


def personalize(user_name: str, message: str) -> str:
    """Attach the user's name naturally to a response."""
    return f"{user_name}, {message[0].lower() + message[1:]}" if message else message