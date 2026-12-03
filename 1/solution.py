ITEM_INDEX = 0
COUNT_INDEX = 1


def solve(bins: list[int], reverse: bool) -> int:
    frequencies = {}
    for item in bins:
        frequencies[item] = frequencies.get(item, 0) + 1

    pairs = list(frequencies.items())
    pairs.sort(key=lambda pair: pair[COUNT_INDEX], reverse=reverse)

    result = 1
    for index in range(3):
        result *= pairs[index][ITEM_INDEX]
    return result


def solve_part_1(bins: list[int]) -> int:
    return solve(bins, True)


def solve_part_2(bins: list[int]) -> int:
    return solve(bins, False)


with open("test_input.txt") as file:
    test_bins = file.readlines()
    test_bins = list(map(int, test_bins))

assert solve_part_1(test_bins) == 186276
assert solve_part_2(test_bins) == 193050

with open("input.txt") as file:
    bins = file.readlines()
    bins = list(map(int, bins))

print("part 1:", solve_part_1(bins))  # 208811148
print("part 2:", solve_part_2(bins))  # 36672000
