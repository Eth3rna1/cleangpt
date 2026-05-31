"""
Core cleaning functionality implementation for cleangpt
"""

import string


# using a hashset for O(1) searching
VALID_CHARACTERS = set(
    string.ascii_uppercase
    + string.ascii_lowercase
    + string.digits
    + string.punctuation
    + " \n\t"
)

DEFAULT_CHARACTER_WINDOW = 15


def get_char_window(text, i, window_size):
    """
    returns a window of text given the current character
    position (`i`) and the absolute window padding size
    (`window_size`).

    If the window padding happens to go out of bounds,
    it will clamp to the nearest valid index; 0 for left
    padding, and len(text) - 1 for right padding.

    :param        str text: The text to extract a window from
    :param           int i: The current character index
    :param int window_size: The absolute window padding size
    """
    low = i - window_size if i - window_size >= 0 else 0
    high = i + window_size if i + window_size < len(text) else len(text) - 1
    return text[low : high + 1]


def collapse_extra_spaces(text) -> tuple[str, int]:
    """
    Returns the new text and count of spaces deleted
    """

    n = len(text)

    if n == 0:
        return "", 0

    count = 0

    buffer = []
    ptr = 0

    while ptr + 1 < n:
        curr_char = text[ptr]
        next_char = text[ptr + 1]

        if curr_char == " " and next_char == " ":
            count += 1
            ptr += 1
            continue

        buffer.append(text[ptr])
        ptr += 1

    if ptr < n:
        buffer.append(text[ptr])

    return "".join(buffer), count


def clean_text(text: str, memo, char_win=DEFAULT_CHARACTER_WINDOW) -> str:
    """
    Core entry point function

    :param  str text: The text to clean
    :param Memo memo: A cache instance to store invalid characters
    :param  char_win: The absolute character window padding size
    """
    n = len(text)

    modifications = 0

    for i in range(n):
        char = text[i]
        if char not in VALID_CHARACTERS:
            print(
                f"Char: {i} >> {char!r}   within  {get_char_window(text, i, char_win)!r}"
            )

            if not memo.contains(char):
                memo.update(char, "")
                new_char = input(
                    f"Replacement for {char!r} (Press `Enter` to remove char): "
                )
                memo.update(char, new_char)

    for char, new_char in memo.iter():
        modifications += text.count(char)
        text = text.replace(char, new_char)

    text, count = collapse_extra_spaces(text)

    modifications += count

    print(f"\nPerformed `{modifications}` modifications: \n")

    return text
