from utils import read_lines

def part1(lines: list[str]) -> int:
    count = 0
    for l in range(len(lines)):
        for c in range(len(lines[l])):
            if lines[l][c] == "#":
                for i in range(len(lines[l]) - c - 1):
                    if lines[l][c + i + 1] == "#" and l + i + 1< len(lines) and lines[l + i + 1][c] == "#" and lines[l + i + 1][c + i + 1] == "#":
                        count += 1
    return count


def part2(lines: list[str]) -> int:
    count = 0
    for l in range(len(lines)):
        for c in range(len(lines[l])):
            if lines[l][c] == "#":
                for i in range(len(lines[l]) - c - 1):
                    for j in range(len(lines) - l - 1):
                        if lines[l + j + 1][c + i + 1] == "#":
                            if  j==i and l+j+1 < len(lines) and  l+2*j+2 < len(lines) and c-i-1 >= 0 and lines[l + j + 1][c - i - 1] == "#" and lines[l + 2*j + 2][c] == "#":
                                count += 1
                            else:
                                if 0 <= l + i + 1 < len(lines) and 0 <= l+j+i+2 < len(lines) and c - j - 1 >= 0 and lines[l + i + 1][c - j - 1] == "#" and lines[l + j + i + 2][c + i - j] == "#":
                                    count += 1
    return part1(lines) + count

if __name__ == "__main__":
    example = read_lines(__file__, "example.txt")
    print("Przykład część 1:", part1(example))
    print("Przykład część 2:", part2(example))

    data = read_lines(__file__)
    print("Część 1:", part1(data))
    print("Część 2:", part2(data))