import re


MAX_NUM = 100
MIN_NUM = 0

# actual pwd: n of times the dial is left
# pointing at 0 after any rotation in the
# sequence

def limit_number (number):
    """
    Limit the number
    """
    if (number >= MAX_NUM or number < MIN_NUM):
        return (number % MAX_NUM)
    else:
        return number

# opening and reading instructions file
with open("day1_input.txt", "r") as file:
    curr_num = int(50)
    pwd = 0

    for rotation in file:
        prev_num = curr_num
        rotation = rotation.strip() # removes newline
        print(rotation)
        match = re.search(r'([A-Za-z])(\d+)', rotation)
        direction = match.group(1)
        number = int(match.group(2))
        print(f'Rotate {direction} {number} of times')
        if direction == 'L':
            number = - number
        elif direction == 'R':
            pass
        curr_num += number
        # number of full rotations
        full_rotations = int(number/MAX_NUM)
        zero_crossings = abs(full_rotations)
        # if we have made at least one revolution but previous and current number is 0
        # then do not count last crossing
        if full_rotations and not prev_num and not limit_number(curr_num):
            zero_crossings -= 1
        # check if it has crossed 0 after taking away integer revolutions
        if ((curr_num - MAX_NUM*full_rotations) < MIN_NUM or (curr_num - MAX_NUM*full_rotations) > MAX_NUM) and prev_num:
            zero_crossings += 1
        print(f'There have been {zero_crossings} zero crossings')
        curr_num = limit_number(curr_num)
        print(f'Current number is {curr_num}')
        if not curr_num:
            pwd += 1
        pwd += zero_crossings
        print(f'Current pwd is {pwd}')



print('Final password: ', pwd)
