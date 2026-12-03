def read_input():
    with open("input.txt", "r") as f:
        return f.read().splitlines()   # bez "\n" na końcu linii


def is_square(data, x, y, offset):
    # sprawdzamy długość wiersza x+offset, nie x
    if x + offset >= len(data) or y + offset >= len(data[x + offset]):
        return False
    return (data[x][y] == "#"
            and data[x][y + offset] == "#"
            and data[x + offset][y] == "#"
            and data[x + offset][y + offset] == "#")

def solve_part1(data):
    squares = []
    for row, line in enumerate(data):
        for index, char in enumerate(line):
            if char != "#":
                continue
            for next_index in range(index + 1, len(line)):
                if line[next_index] == "#":
                    offset = next_index - index
                    if is_square(data, row, index, offset):
                        squares.append((row, index, offset))
    return len(squares)

def solve_part2(data):
    points = {(r, c) for r, line in enumerate(data) for c, ch in enumerate(line) if ch == "#"}
    count = 0
    for a in points:
        for b in points:
            if a == b:
                continue
            dr, dc = b[0] - a[0], b[1] - a[1]
            if (b[0] - dc, b[1] + dr) in points and (a[0] - dc, a[1] + dr) in points:
                count += 1
    return count // 4

if __name__ == "__main__":
    riddle_input = read_input()

    print(solve_part1(riddle_input))
    print(solve_part2(riddle_input))