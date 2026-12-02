test_input = """roygbvroygbvroygbv
"""

pattern = 'roygbv'

def solve_a(input_data: str):
    dist = 0
    pos = 0

    for i in input_data.strip():
        dist += 1
        pos += 1
        if pos >= len(pattern):
            pos = 0

        while pattern[pos] != i:
            dist += 1
            pos += 1

            if pos >= len(pattern):
                pos = 0

    return dist

order = 'rvbgyo'
def solve_b(input_data: str):
    counts = {}
    for i in input_data.strip():
        if i not in counts:
            counts[i] = 0
        counts[i] += 1
    
    new_program = ''
    for i in order:
        if i not in counts:
            continue
        new_program += (i * counts[i])
    
    return solve_a(new_program)
