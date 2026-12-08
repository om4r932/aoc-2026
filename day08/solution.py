from math import isqrt

def read_input(file_path):
    with open(file_path, 'r', encoding="utf-8") as input_file:
        lines = input_file.read().splitlines()

    seed = lines[0].replace('Seed: ', '')
    password_start = int(lines[1].replace('Password start: ', ''))
    password_length = int(lines[2].replace('Password length: ', ''))
    return seed, password_start, password_length

def char_at(seed, position):
    seed_length = len(seed)
    if seed_length == 1:
        return seed

    while position >= seed_length:
        distance_after_seed = position - seed_length
        block_index = (isqrt(8 * distance_after_seed + 1) - 1) // 2
        block_start = seed_length + block_index * (block_index + 1) // 2
        offset_in_block = position - block_start
        position = 2 * block_index - offset_in_block

    return seed[position]

def find_password(seed, password_start, password_length):
    first_position = password_start - 1
    return ''.join(
        char_at(seed, position)
        for position in range(first_position, first_position + password_length)
    )

def main():
    seed, password_start, password_length = read_input('test.txt')
    print("PART 1: ", find_password(seed, password_start, password_length))
    print("PART 2: ", find_password(seed, password_start + 100000000000000, password_length))

if __name__ == "__main__":
    main()