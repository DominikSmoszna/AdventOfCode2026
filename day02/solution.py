from utils import read_lines
from itertools import cycle

def part1(lines: list[str]) -> int:
    waypoints = ["r", "o", "y", "g", "b", "v"]
    program = list(lines[0])
    i = 0
    count = 0
    for w in cycle(waypoints):
        if program[i] == w:
            i +=1
        if i == len(program):
            break
        count += 1
    return count


def part2(lines: list[str]) -> int:
    waypoints = ["r", "o", "y", "g", "b", "v"]
    program = list(lines[0])
    new_program = []
    next_waypoint = waypoints[0]

    for i in range(len(waypoints)):
        for p in program:
            if p == next_waypoint:
                new_program.append(next_waypoint)
        next_waypoint = waypoints[-i-1]
    print(program)
    print(len(program))
    print(new_program)
    print(len(new_program))

    i = 0
    count = 0
    if new_program[0] == waypoints[0]:
        count += len(waypoints)
    for w in cycle(waypoints):
        if new_program[i] == w:
            i +=1
        if i == len(new_program):
            break
        count += 1
    return count

if __name__ == "__main__":
    example = read_lines(__file__, "example.txt")
    print("Przykład część 1:", part1(example))
    print("Przykład część 2:", part2(example))

    data = read_lines(__file__)
    print("Część 1:", part1(data))
    print("Część 2:", part2(data))