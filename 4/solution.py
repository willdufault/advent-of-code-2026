import functools
import math

MISSING = "?"


def check_prefix(prefix: list[str], barcode: list[str]) -> bool:
    for barcode_index, barcode_color in enumerate(barcode):
        prefix_index = barcode_index % len(prefix)
        prefix_color = prefix[prefix_index]
        if barcode_color == MISSING:
            continue

        if barcode_color == prefix_color:
            continue

        if prefix_color == MISSING:
            prefix[prefix_index] = barcode_color
            continue

        return False

    return True


def solve_part_1(barcodes: list[str]) -> int:
    result = 0
    for barcode in barcodes:
        barcode = barcode.strip()
        prefix = ""
        for color in barcode:
            prefix += color
            if check_prefix(list(prefix), list(barcode)):
                result += len(prefix)
                break
    return result


def solve_part_2(barcodes: list[str]) -> int:
    big_barcode = "".join([barcode.strip() for barcode in barcodes])
    return solve_part_1([big_barcode])


with open("test_input_part_1.txt") as file:
    test_barcodes = file.readlines()

assert solve_part_1(test_barcodes) == 16

with open("test_input_part_2.txt") as file:
    test_barcodes = file.readlines()

assert solve_part_2(test_barcodes) == 16


with open("input.txt") as file:
    barcodes = file.readlines()

print("part 1:", solve_part_1(barcodes))  # 8073
print("part 2:", solve_part_2(barcodes))  # 1861
