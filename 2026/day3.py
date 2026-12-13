import time
from pathlib import Path

import numpy as np

DATA = Path(__file__).parent / "data" / Path(__file__).stem

# Expected answers for the example input, None = unknown
TEST1 = 5
TEST2 = 5


def part1(lines: list[str]):
    
    grid, trees = process_lines(lines)
    
    return count_squares(grid, trees)

def part2(lines: list[str]):
    grid, trees = process_lines(lines)

    return count_rotated_squares(grid, trees)
    
def process_lines(lines: list[str]) -> tuple[np.ndarray, set]:
    n = len(lines)
    m = len(lines[0])

    grid = np.zeros((n, m), dtype=np.bool)
    trees = set()
    for i in range(n):
        for j in range(m):
            if lines[i][j] == "#":
                grid[i, j] = True 
                trees.add((i, j))

    return grid, trees 


def count_squares(grid: np.ndarray, trees: set) -> int:
    count = 0 
    n, m = grid.shape
    for i, j in trees:
        ii, jj = i + 1, j + 1
        
        while ii < n and jj < m:
            if grid[ii, jj]:
                if grid[i, jj] and grid[ii, j]:
                    count += 1
            ii += 1 
            jj += 1 

    return count


def count_rotated_squares(grid: np.ndarray, trees: set) -> int:
    n, m = grid.shape 
    count = 0 

    for i, j in trees:

        for ii, jj in trees:
            if ii == i and jj == j:
                continue 

            di, dj = ii - i, jj - j 

            if 0 <= i - dj < n and 0 <= j + di < m and 0 <= ii - dj < n and 0 <= jj + di < m:
                if grid[i-dj, j+di] and grid[ii-dj, jj+di]:
                    count += 1

            if 0 <= i + dj < n and 0 <= j - di < m and 0 <= ii + dj < n and 0 <= jj - di < m:
                if grid[i+dj, j-di] and grid[ii+dj, jj-di]:
                    count += 1 

    return count // 8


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
