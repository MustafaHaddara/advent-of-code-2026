test_input = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

def solve_a(input_data: str):
    squares = 0
    rows = input_data.split()
    for y1 in range(len(rows)-1):
        row1 = rows[y1]
        for x1 in range(len(row1)-1):
            if row1[x1] != '#':
                continue

            for size in range(1, len(rows)-y1):
                y2 = y1+size
                x2 = x1+size
                if y2 >= len(rows) or x2 >= len(row1):
                    break

                row2 = rows[y2]
                if row1[x2] == '#' and row2[x1] == '#' and row2[x2] == '#':
                    squares += 1

    return squares


def solve_b(input_data: str):
    pass
