from argparse import ArgumentParser

from days import Day01, Day02, Day03

handlers = [
    None,
    Day01,
    Day02,
    Day03,
]

def main():
    parser = ArgumentParser()
    parser.add_argument('op', choices=['run', 'test'])
    parser.add_argument('day', type=int)
    parser.add_argument('part', type=int)
    args = parser.parse_args()

    if args.op is None:
        raise ValueError("Must supply operation")
    if args.day < 1 or args.day >= len(handlers):
        raise ValueError("Invalid day")
    if args.part < 1 or args.part > 2:
        raise ValueError("Invalid part")

    handler = handlers[args.day]

    input_data = handler.test_input
    if args.op == "run":
        day = str(args.day)
        if args.day < 10:
            day = '0' + day

        with open(f'inputs/Day{day}.txt') as f:
            input_data = f.read()

    if args.part == 1:
        result = handler.solve_a(input_data)
    elif args.part == 2:
        result = handler.solve_b(input_data)

    print(result)


if __name__ == '__main__':
    main()
