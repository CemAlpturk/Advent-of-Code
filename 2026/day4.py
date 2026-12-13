import time
from pathlib import Path

DATA = Path(__file__).parent / "data" / Path(__file__).stem

# Expected answers for the example input, None = unknown
TEST1 = 16
TEST2 = 16


def part1(lines: list[str]):
    n = 0 
    for seq in lines:
        n += min_k(seq)
    return n


def part2(lines: list[str]):
    
    seq = "".join(lines)
    return min_k(seq)


def min_k(seq: str) -> int:

    for k in range(1, len(seq)):
        miss = False
        for i in range(k):
            subseq = set(seq[i::k])
            if "?" in subseq:
                subseq.remove("?")
            if len(subseq) > 1:
                miss = True 
                break
        if not miss:
            return k 

    return len(seq)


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
