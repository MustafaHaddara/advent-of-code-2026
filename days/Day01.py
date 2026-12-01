test_input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

def solve_a(input_data: str):
    counts: dict[int, int] = {}
    for line in input_data.split():
        item_id = int(line.strip())
        if item_id not in counts:
            counts[item_id] = 0
        counts[item_id] += 1

    sorts = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    
    total = 1
    for item in sorts[:3]:
        total *= item[0]

    return total


def solve_b(input_data: str):
    counts: dict[int, int] = {}
    for line in input_data.split():
        item_id = int(line.strip())
        if item_id not in counts:
            counts[item_id] = 0
        counts[item_id] += 1

    sorts = sorted(counts.items(), key=lambda item: item[1])
    
    total = 1
    for item in sorts[:3]:
        total *= item[0]

    return total
