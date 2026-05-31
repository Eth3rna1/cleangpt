import string

VALID_CHARACTERS = string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation + " \n\t"

DEFAULT_CHARACTER_WINDOW = 15

def get_char_window(text, i, window_size):
    low = i - window_size if i - window_size >= 0 else 0
    high = i + window_size if i + window_size < len(text) else len(text) - 1
    return text[low: high]

def collapse_extra_spaces(text) -> tuple[str, int]:
    """
    Returns the amount of extra spaces found
    """
    n = len(text)

    if n == 0:
        return 0

    count = 0
    prev_char = text[0]
    buffer = [prev_char]
    ptr = 1

    while ptr < n:
        curr_char = text[ptr]

        if curr_char == " " and prev_char == " ":
            ptr += 1
            count += 1
            continue

        buffer.append(curr_char)
        prev_char = curr_char
        ptr += 1

    return "".join(buffer), count

def clean_text(text: str, memo, char_win=DEFAULT_CHARACTER_WINDOW) -> str:
    n = len(text)

    modifications = 0

    for i in range(n):
        char = text[i]
        if char not in VALID_CHARACTERS:
            print(f"Char: {i} >> {char!r}   within  {get_char_window(text, i, char_win)!r}")

            if not memo.contains(char):
                memo.update(char, "")
                new_char = input(f"Replacement for {char!r} (Press `Enter` to remove char): ")
                memo.update(char, new_char)

    orig_space_count = text.count(" ")

    for char, new_char in memo.iter():
        modifications += text.count(char)
        text = text.replace(char, new_char)

    text, count = collapse_extra_spaces(text)

    modifications += count

    print(f"\nPerformed `{modifications}` modifications: \n")

    return text
