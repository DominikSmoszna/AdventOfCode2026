from pathlib import Path

def read_input(day_file: str, name: str = "input.txt") -> str:
    return (Path(day_file).parent / name).read_text(encoding="utf-8").strip()


def read_lines(day_file: str, name: str = "input.txt") -> list[str]:
    return read_input(day_file, name).splitlines()