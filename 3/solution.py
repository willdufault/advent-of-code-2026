from pathlib import Path

TREE = "#"


def solve_part_1(forest: list[str]) -> int:
    rows = len(forest)
    columns = len(forest[0])

    result = 0
    for row_index in range(rows):
        for column_index in range(columns):
            if forest[row_index][column_index] != TREE:
                continue

            max_distance = min(rows - row_index, columns - column_index)
            for distance in range(1, max_distance):
                bottom_left = forest[row_index + distance][column_index] == TREE
                top_right = forest[row_index][column_index + distance] == TREE
                bottom_right = (
                    forest[row_index + distance][column_index + distance] == TREE
                )
                if bottom_left and top_right and bottom_right:
                    result += 1
    return result


def solve_part_2(forest: list[str]) -> int:
    rows = len(forest)
    columns = len(forest[0])

    result = 0
    for row_index in range(rows):
        for column_index in range(columns):
            if forest[row_index][column_index] != TREE:
                continue

            max_distance = min(rows - row_index, columns - column_index)
            for distance in range(1, max_distance):
                max_offset = min(column_index, rows - row_index - distance - 1)
                for offset in range(max_offset + 1):
                    bottom_left = (
                        forest[row_index + distance][column_index - offset] == TREE
                    )
                    top_right = (
                        forest[row_index + offset][column_index + distance] == TREE
                    )
                    bottom_right = (
                        forest[row_index + distance + offset][
                            column_index + distance - offset
                        ]
                        == TREE
                    )
                    if bottom_left and top_right and bottom_right:
                        result += 1
    return result


def read_test_inputs(directory: str) -> list[list[str]]:
    test_inputs = []
    test_paths = sorted(
        Path(directory).iterdir(), key=lambda path: (len(path.name), path.name)
    )
    for test_path in test_paths:
        test_inputs.append(test_path.read_text().split())
    return test_inputs


part_1_test_inputs = read_test_inputs("test_inputs/part_1")
part_2_test_inputs = read_test_inputs("test_inputs/part_2")

assert solve_part_1(part_1_test_inputs[0]) == 1
assert solve_part_1(part_1_test_inputs[1]) == 1
assert solve_part_1(part_1_test_inputs[2]) == 1
assert solve_part_1(part_1_test_inputs[3]) == 1
assert solve_part_1(part_1_test_inputs[4]) == 2
assert solve_part_1(part_1_test_inputs[5]) == 2
assert solve_part_1(part_1_test_inputs[6]) == 2
assert solve_part_1(part_1_test_inputs[7]) == 2
assert solve_part_1(part_1_test_inputs[8]) == 5
assert solve_part_1(part_1_test_inputs[9]) == 30

# fmt:off
assert solve_part_2([".#.#",
                     "....",
                     ".#.#",
                     "...."]) == 1
assert solve_part_2([".#..",
                     "...#",
                     "#...",
                     "..#."]) == 1
# fmt:on
assert solve_part_2(part_2_test_inputs[0]) == 1
assert solve_part_2(part_2_test_inputs[1]) == 1
assert solve_part_2(part_2_test_inputs[2]) == 1
assert solve_part_2(part_2_test_inputs[3]) == 1
assert solve_part_2(part_2_test_inputs[4]) == 6
assert solve_part_2(part_2_test_inputs[5]) == 6
assert solve_part_2(part_2_test_inputs[6]) == 5
assert solve_part_2(part_2_test_inputs[7]) == 196

with open("input.txt") as file:
    forest = file.readlines()
    forest = list(map(str.strip, forest))

print("part 1:", solve_part_1(forest))  # 322
print("part 2:", solve_part_2(forest))  # 1281
