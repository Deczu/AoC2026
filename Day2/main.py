from collections import Counter

# get len
PATTERN = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
PATTERN_LEN = len(PATTERN)


def read_instruction(path):
    with open(path) as f:
        instruction = f.read().strip()
        instruction_len = len(instruction)
    return instruction, instruction_len

def count_pos(instruction,instruction_len):
    dist = 0
    pos = 1
    inst_pos = 0

    while inst_pos != instruction_len:
        while instruction[inst_pos] != PATTERN[pos]:
            pos += 1
            pos %= PATTERN_LEN
            dist += 1
        pos += 1
        pos %= PATTERN_LEN
        dist += 1
        inst_pos += 1
    return dist

def count_pos_refactor(instruction,instruction_len):
    dist = 0
    pos = 1
    inst_pos = 0
    while inst_pos != instruction_len:
        if instruction[inst_pos] == PATTERN[pos]:
            inst_pos +=1
        dist += 1
        pos +=1
        pos %= PATTERN_LEN
    return dist


def longest_instruction(stats):
    return "".join(c * stats[c] for c in "rvbgyo")

if __name__ == "__main__":
    #read data
    instr, instr_len = read_instruction("input.txt")
    #part one
    print(count_pos(instr,instr_len))
    print(count_pos_refactor(instr,instr_len))
    print(count_pos(longest_instruction(Counter(instr)),instr_len))
    print(count_pos_refactor(longest_instruction(Counter(instr)),instr_len))

