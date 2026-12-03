import os

ITEM_INDEX = 0
COUNT_INDEX = 1


def solve(data: list[int], reverse: bool) -> int:
    frequencies = {}
    for item in data:
        frequencies[item] = frequencies.get(item, 0) + 1

    pairs = list(frequencies.items())
    pairs.sort(key=lambda pair: pair[COUNT_INDEX], reverse=reverse)

    result = 1
    for index in range(3):
        result *= pairs[index][ITEM_INDEX]
    return result


def solve_part_1(data: list[int]) -> int:
    return solve(data, True)


def solve_part_2(data: list[int]) -> int:
    return solve(data, False)


test_data = """\
57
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
76"""
test_data = list(map(int, test_data.split()))
assert solve_part_1(test_data) == 186276
assert solve_part_2(test_data) == 193050

with open("input.txt") as file:
    data = file.readlines()
    data = list(map(int, data))

print("part 1:", solve_part_1(data))  # 208811148
print("part 2:", solve_part_2(data))  # 36672000
