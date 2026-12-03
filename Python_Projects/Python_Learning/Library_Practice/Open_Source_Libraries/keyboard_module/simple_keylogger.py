import keyboard
from typing import Final

pressed_keys: list[keyboard.KeyboardEvent] = keyboard.record()

SPECIAL_KEYS: Final[list[str]] = ["space", "enter"]

def filter_pressed_keys() -> list[str] | None:

    filtered_keys: list[str] = []

    if not pressed_keys:
        return None

    for pressed_key in pressed_keys:

        if pressed_key.event_type != keyboard.KEY_DOWN or pressed_key.name in keyboard.all_modifiers:
            continue

        if pressed_key.name in SPECIAL_KEYS:
            filtered_keys.append(pressed_key.name)

        elif len(pressed_key.name) == 1:
            filtered_keys.append(pressed_key.name)

    return filtered_keys

def print_keys(filtered_keys: list[str]) -> None:

    for key in filtered_keys:

        if key in SPECIAL_KEYS:

            if key == "space":
                print(" ", end="")

            elif key == "enter":
                print()

        else:
            print(key, end="")

print(pressed_keys)

filtered_keys = filter_pressed_keys()

if filtered_keys is None:
    pass
else:
    print_keys(filtered_keys)