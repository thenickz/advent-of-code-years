def load_input(path):
    with open(path, 'r', encoding='utf-8') as file:
        input = file.read()

    return input.splitlines()


def biggest_number(hash_map: dict):
    keys = list(hash_map.keys())
    values = list(hash_map.values())
    items = list(hash_map.items())
    mx = items[0]
    for i in range(1, len(items)):
        if items[i][1] > mx[1]:
            mx = items[i]

    return mx


def part1(input_list):
    print('=== PART 1 ===')

    counts = {}

    for x in input_list:
        check = counts.get(x)
        if check:
            counts.update({x: check+1})
        else:
            counts.update({x: 1})

    first_number = biggest_number(counts)
    counts.pop(first_number[0])

    second_number = biggest_number(counts)
    counts.pop(second_number[0])

    third_number = biggest_number(counts)

    print(first_number, second_number, third_number)
    print(int(first_number[0]) * int(second_number[0]) * int(third_number[0]))


def smallest_number(hash_map: dict):
    keys = list(hash_map.keys())
    values = list(hash_map.values())
    items = list(hash_map.items())
    mi = items[0]
    for i in range(1, len(items)):
        if items[i][1] < mi[1]:
            mi = items[i]

    return mi


def part2(input_list):
    print('=== PART 2 ===')

    hash_map = {}

    for x in input_list:
        check = hash_map.get(x)
        if check:
            hash_map.update({x: check+1})
        else:
            hash_map.update({x: 1})

    first_number = smallest_number(hash_map)
    hash_map.pop(first_number[0])

    second_number = smallest_number(hash_map)
    hash_map.pop(second_number[0])

    third_number = smallest_number(hash_map)

    print(first_number, second_number, third_number)
    print(int(first_number[0]) * int(second_number[0]) * int(third_number[0]))


if __name__ == "__main__":
    print('> Day 01 <')
    input_list = load_input('2026/day01/data.txt')
    # input_list = load_input('2026/day01/test.txt')
    part1(input_list)
    part2(input_list)
