def load_input(path):
    with open(path, 'r', encoding="utf-8") as file:
        data = file.read()
    return data


def load_test(path):
    data = load_input(path).splitlines()
    tests = map(lambda s: s.split(), data)
    return list(tests)


class Program:
    def __init__(self, program):
        self.program = program
        self.waypoints = "roygbv"
        self.waypoints_size = len(self.waypoints)
        self.cursor = 0
        self.distance = 0

    def peek(self, offset=0):
        return self.waypoints[self.cursor + offset]

    def advance(self, number=1):
        self.cursor = (self.cursor + number) % self.waypoints_size
        self.distance += 1
        return self.peek()

    def run(self):
        last_target = self.peek()
        next_target = False
        for target in self.program:
            if target == last_target:
                next_target = True
            while target != self.peek() or next_target:
                position = self.advance()
                next_target = False
            last_target = target


def part_1(data):
    program = Program(data)
    program.run()
    return program.distance


def tests(tests_list, part=1):
    if part == 1:
        print("--- Tests part 1 ---")
        for t, r in tests_list:
            test_value = part_1(t)
            result = "APPROVED" if (test_value == int(r)) else "FAILED"
            print(f"{result} | {t=}: {r=} == {test_value=}")
    elif part == 2:
        print("--- Tests part 2 ---")
        print('Not done yet')
    else:
        print(
            f"Wrong input. {part=} is not a valid input, only values (1 or 2)")


if __name__ == "__main__":
    print("> Day 2 <")
    # tests(load_test("2026/day02/test.txt"), 1)
    print("--- Part 1 ---")
    data = load_input("2026/day02/data.txt")
    print(part_1(data))
