from icecream import ic
import time


def load_input(path):
    with open(path, 'r', encoding="utf-8") as file:
        data = file.read()
    return data


def load_test(path):
    data = load_input(path).splitlines()
    tests = map(lambda s: s.split(), data)
    return list(tests)


class Waypoints:
    def __init__(self):
        self.waypoints = "roygbv"
        self.waypoints_size = len(self.waypoints)
        self.commands = {
            'o': 1,
            'r': 6,
            'o': 0,
            'y': 0,
            'g': 0,
            'b': 3,
            'v': 5
        }
        self.position = 0
        self.distance = 0
        self.show()

    def peek(self, offset=0):
        return self.waypoints[self.position + offset]

    def advance(self, number=1):
        self.position = (self.position + number) % self.waypoints_size
        self.show()
        return self.peek()

    def run_command(self, command):
        return self.commands[command]

    def show(self):
        ic(self.waypoints)
        ic(f"{' ' * (self.position - 1)}^")


def part_1(program):
    ic.disable()
    waypoints = Waypoints()
    distance = 0
    count = 0
    last_target = 'r'
    next_target = False
    ic(f"{program=}")
    total = 30  # largura da barra
    n = len(program)
    print(f"program size: ", n)
    for pos, target in enumerate(program, start=1):
        i = int(pos / n * total)
        barra = "█" * i + "-" * (total - i)
        print(f"\r[{barra}] {pos / n:>4.0%} |  ", end="", flush=True)
        time.sleep(0.01)
        ic(f"command update: {target}")
        position = waypoints.peek()
        ic('INSIDE-----------')
        if target == last_target:
            next_target = True
        while target != waypoints.peek() or next_target:
            count += 1
            ic()
            ic(f"{count:^3}: {target=} | {position=} | {distance=}")
            distance += 1
            position = waypoints.advance()
            next_target = False
        last_target = target
        ic('OUTSIDE-----------')

        ic(f"{count:^3}: {target=} | {position=} | {distance=}")
    ic.enable()
    print()
    return distance


def tests(tests_list):
    for t, r in tests_list:
        test_value = part_1(t)
        result = test_value == int(r)
        print(f"{t=}: {r=} {test_value=} | {result=}")


if __name__ == "__main__":
    ic("> Day 2 <")
    # tests(load_test("2026/day02/test.txt"))
    data = load_input("2026/day02/data.txt")
    # print(data)
    print(part_1(data))
