import time
from pathlib import Path
from itertools import product
from tqdm import tqdm 

DATA = Path(__file__).parent / "data" / Path(__file__).stem

# Expected answers for the example input, None = unknown
TEST1 = 4268
TEST2 = 35332647


def part1(lines: list[str]):
    commands = tuple(lines[0].split(" "))
    
    nums = {0}
    for cmds in product(commands, repeat=3):
        vals = simulate(cmds)
        nums.update(vals)

    return sum(nums)


def part2(lines: list[str]):
    commands = tuple(lines[0].split(" "))

    nums = {0}
    todo = {0}

    while todo:
        val = todo.pop()
        for command in commands:
            nval = button(command, val)
            if nval not in nums:
                nums.add(nval)
                todo.add(nval)


    return sum(nums)

def button(command: str, val: int) -> int:
    if command == "[oct]":
        nval = octal(val)
    elif command == "[bksp]":
        nval = bksp(val)
    elif "->" in command:
        a, b = tuple(map(int, command[1:-1].split("->")))
        nval = replace(val, a, b)
    elif "/" in command:
        num = int(command[2:-1])
        nval = div(val, num)
    elif "*" in command:
        num = int(command[2:-1])
        nval = mult(val, num)
    else:
        num = int(command[1:-1])
        nval = append(val, num)

    if nval <= 9999:
        val = nval

    return val


def simulate(commands: tuple[str, ...]) -> set[int]:
    val = 0
    vals = set()
    for command in commands:
        val = button(command, val)
        vals.add(val)

    return vals

def append(val: int, num: int) -> int:
    return val * 10 + num

def mult(val: int, num: int) -> int:
    return val * num 

def div(val: int, num: int) -> int:
    return val // num 

def replace(val: int, a: int, b: int) -> int:
    sval = str(val)
    sval = sval.replace(str(a), str(b))
    return int(sval)

def octal(val: int) -> int:
    return int(oct(val)[2:])

def bksp(val: int) -> int:
    return val // 10


def read_input(name: str) -> list[str]:
    path = DATA / name
    return path.read_text().splitlines() if path.exists() else []


def run(label: str, solve, test: list[str], expected) -> None:
    for kind, lines in (("test", test), ("real", read_input("input.txt"))):
        if not lines:
            continue
        start = time.perf_counter()
        result = solve(lines)
        elapsed = time.perf_counter() - start
        if result is None:
            return
        wrong = kind == "test" and expected is not None and result != expected
        note = f"  WRONG, expected {expected}" if wrong else ""
        print(f"{label} {kind}: {result} ({elapsed:.6f}s){note}", flush=True)
        if wrong:
            return


if __name__ == "__main__":
    test = read_input("test.txt")
    run("Part1", part1, test, TEST1)
    run("Part2", part2, read_input("test2.txt") or test, TEST2)
