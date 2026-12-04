"""Date and time """

from datetime import datetime


def get_current_time() -> str:
    now = datetime.now()
    formatted_time = now.strftime("%I:%M %p").lstrip("0")
    return f"It's currently {formatted_time}."


def get_current_date() -> str:
    today = datetime.now()
    return f"Today is {today.strftime('%A, %B %d, %Y')}."
