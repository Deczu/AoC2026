import math

def construct_count_dict(input_path):
    with open(input_path, "r") as file:
        data = file.read().splitlines()
        count_dict = dict()
        for line in data:
            if line not in count_dict:
                count_dict[line] = 1
            else:
                count_dict[line] += 1
    return count_dict

def solve(input_path):
    # part one
    count_dict = construct_count_dict(input_path)
    top_3_keys = lambda d: [
        int(k) for k, _ in sorted(d.items(), key=lambda item: item[1], reverse=True)[:3]
    ]
    print(top_3_keys(count_dict))
    return math.prod(top_3_keys(count_dict))


def solve2(input_path):
    #   part two
    count_dict = construct_count_dict(input_path)
    least_3_keys = lambda d: [
        int(k) for k, _ in sorted(d.items(), key=lambda item: item[1], reverse=True)[-3:]
    ]
    return math.prod(least_3_keys(count_dict))

if __name__ == "__main__":
    print(solve("input.txt"))
    print(solve2("input.txt"))
