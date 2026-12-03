NO_SOLUTION = -1
WAYPOINTS = "roygbv"
WAYPOINTS_ORDER = "rvbgyo"


def solve(program: str) -> int:
    distance = 0
    for next_waypoint in program:
        distance += 1
        while WAYPOINTS[distance % len(WAYPOINTS)] != next_waypoint:
            distance += 1
    return distance


def solve_part_1(program: str) -> int:
    return solve(program)


def solve_part_2(program: str) -> int:
    reordered = sorted(
        list(program), key=lambda waypoint: WAYPOINTS_ORDER.index(waypoint)
    )
    program = "".join(reordered)
    return solve(program)


assert solve_part_1("obbvb") == 16
assert solve_part_1("roygbv") == 11
assert solve_part_1("vbgyor") == 30
assert solve_part_1("vvvvvv") == 35

assert solve_part_2("rybryb") == 32
assert solve_part_2("vrvbvg") == 33
assert solve_part_2("groovyyoyo") == 55
assert solve_part_2("roygbvroygbvroygbv") == 103

with open("input.txt") as file:
    program = file.read().strip()

print("part 1:", solve_part_1(program))
print("part 2:", solve_part_2(program))
