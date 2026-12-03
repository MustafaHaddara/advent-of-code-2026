test_input = """
#####
#####
#####
#####
#####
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
    squares = 0
    rows = input_data.split()
    for y1 in range(len(rows)-1):
        row1 = rows[y1]
        for x1 in range(len(row1)-1):
            if row1[x1] != '#':
                continue

            # regular squares
            for size in range(1, len(rows)-y1):
                y2 = y1+size
                x2 = x1+size
                if y2 >= len(rows) or x2 >= len(row1):
                    break

                row2 = rows[y2]
                if row1[x2] == '#' and row2[x1] == '#' and row2[x2] == '#':
                    squares += 1

            for y2 in range(y1+1, len(rows)):
                row2 = rows[y2]
                for x2 in range(x1):
                    if row2[x2] != '#':
                        continue

                    # two trees: one at x1,y1 and one at x2,y2
                    # to get the 90 rotation, we need the differences
                    rise = y2 - y1
                    run = x1 - x2

                    y3 = y1 + run
                    x3 = x1 + rise

                    y4 = y2 + run
                    x4 = x2 + rise

                    # print(f'{x1},{y1} | {x2},{y2} | {x3},{y3} | {x4},{y4}', end='')
                    if (y3 == y1 and x3 == x1) or (y3 == y2 and x3 == x2) or (y4 == y1 and x4 == x1) or (y4 == y2 and x4 == x2):
                        # print(' dupe')
                        continue
                    if y3 >= len(rows) or y4 >= len(rows) or x3 >= len(row1) or x4 >= len(row1):
                        # print(' too tall')
                        continue
                    if y3 < 0 or y4 < 0 or x3 < 0 or x4 < 0:
                        # print(' too short')
                        continue

                    if rows[y3][x3] == '#' and rows[y4][x4] == '#':
                        # print(' success')
                        squares += 1


    return squares
