import sys


def repeat_pattern(length, pattern):
    """
    Repeat a text pattern until it has the exact length needed.
    """
    result = ""

    while len(result) < length:
        result += pattern

    return result[:length]


def get_rectangle_style(rectangle_type):
    """
    Return the characters used to draw each rectangle style.
    """
    if rectangle_type == "B":
        return "B", "/", "/", " "

    if rectangle_type == "C":
        return "O", "xA", "x", "OB"

    return "o", "-", "|", " "


def rectangle(width, height, rectangle_type="A"):
    """
    Print a rectangle using different drawing styles.

    Type A:
    - 'o' for the corners
    - '-' for horizontal borders
    - '|' for vertical borders
    - spaces inside the rectangle

    Type B:
    - 'B' for the corners
    - '/' for the borders
    - spaces inside the rectangle

    Type C:
    - 'O' for the corners
    - 'xA' pattern for horizontal borders
    - 'x' for vertical borders
    - 'OB' pattern inside the rectangle

    If width or height is less than 1, nothing is printed.
    """
    if width < 1 or height < 1:
        return

    rectangle_type = rectangle_type.upper()

    corner, horizontal_pattern, vertical_border, inside_pattern = get_rectangle_style(rectangle_type)

    if width == 1:
        print(corner)

        for row in range(height - 2):
            print(vertical_border)

        if height > 1:
            print(corner)

        return

    top_bottom_line = corner + repeat_pattern(width - 2, horizontal_pattern) + corner

    if height == 1:
        print(top_bottom_line)
        return

    middle_line = vertical_border + repeat_pattern(width - 2, inside_pattern) + vertical_border

    print(top_bottom_line)

    for row in range(height - 2):
        print(middle_line)

    print(top_bottom_line)


def main():
    if len(sys.argv) == 3 or len(sys.argv) == 4:
        try:
            width = int(sys.argv[1])
            height = int(sys.argv[2])

            if len(sys.argv) == 4:
                rectangle_type = sys.argv[3]
            else:
                rectangle_type = "A"

            rectangle(width, height, rectangle_type)

        except ValueError:
            print("Los argumentos deben ser números enteros")
    else:
        print("Uso: python Ap09_Play_Game.py <ancho> <alto> <tipo>")

if __name__ == "__main__":
    main()