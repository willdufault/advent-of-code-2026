import math
import sys

# Required for part 2
sys.setrecursionlimit(6000)

MAX_PRESSES = 3
FOUR_DIGITS = 9999
BUTTON_ARROW = "->"


def extract_buttons(input_buttons: str) -> list[str]:
    buttons = []
    for button in input_buttons.split():
        buttons.append(button.lstrip("[").rstrip("]"))
    return buttons


def convert_to_octal(number: int) -> int:
    if number == 0:
        return 0

    result = ""
    exponent = math.ceil(math.log(number, 8))
    for current in range(exponent, -1, -1):
        digit, number = divmod(number, 8**current)
        result += str(digit)
    return int(result)


def apply_button(current: int, button: str) -> int:
    if button.isdigit():
        return current * 10 + int(button)
    elif button.startswith("*"):
        return current * int(button[1:])
    elif button.startswith("/"):
        return current // int(button[1:])
    elif BUTTON_ARROW in button:
        from_int, to_int = button.split(BUTTON_ARROW)
        return int(str(current).replace(from_int, to_int))
    elif button == "oct":
        return convert_to_octal(current)
    elif button == "bksp":
        return current // 10
    else:
        raise


def _solve_part_1(
    current: int, presses: int, seen: set[int], buttons: list[str]
) -> None:
    if presses > MAX_PRESSES:
        return

    seen.add(current)

    for button in buttons:
        new_current = apply_button(current, button)
        _solve_part_1(new_current, presses + 1, seen, buttons)


def solve_part_1(buttons: list[str]) -> int:
    seen = set()
    _solve_part_1(0, 0, seen, buttons)
    return sum(seen)


def _solve_part_2(current: int, seen: set[int], buttons: list[str]) -> None:
    if current > FOUR_DIGITS:
        return

    if current in seen:
        return
    seen.add(current)

    for button in buttons:
        new_current = apply_button(current, button)
        _solve_part_2(new_current, seen, buttons)


def solve_part_2(buttons: list[str]) -> int:
    seen = set()
    _solve_part_2(0, seen, buttons)
    return sum(seen)


with open("test_input.txt") as file:
    test_buttons = file.read().strip()
    test_buttons = extract_buttons(test_buttons)

assert solve_part_1(test_buttons) == 4268
assert solve_part_2(test_buttons) == 35332647

with open("input.txt") as file:
    buttons = file.read().strip()
    buttons = extract_buttons(buttons)

print("part 1:", solve_part_1(buttons))  # 23672
print("part 2:", solve_part_2(buttons))  # 40676585
