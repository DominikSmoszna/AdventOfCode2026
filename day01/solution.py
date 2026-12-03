import pandas as pd

from utils import read_lines

def part1(lines: list[str]) -> int:
    unique_numbers = set(lines)
    df = pd.DataFrame(columns=["liczba", "ilosc_powtorzen"])
    for number in unique_numbers:
        df.loc[len(df)] = [number, lines.count(number)]
    df = df.sort_values("ilosc_powtorzen", ascending=False)
    df = df.head(3)
    x = 1
    for i in df["liczba"]:
        x = x * int(i)
    return x


def part2(lines: list[str]) -> int:
    unique_numbers = set(lines)
    df = pd.DataFrame(columns=["liczba", "ilosc_powtorzen"])
    for number in unique_numbers:
        df.loc[len(df)] = [number, lines.count(number)]
    df = df.sort_values("ilosc_powtorzen", ascending=False)
    df = df.tail(3)
    x = 1
    for i in df["liczba"]:
        x = x * int(i)
    return x


if __name__ == "__main__":
    example = read_lines(__file__, "example.txt")
    print("Przykład część 1:", part1(example))
    print("Przykład część 2:", part2(example))

    data = read_lines(__file__)
    print("Część 1:", part1(data))
    print("Część 2:", part2(data))