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
        rotation = rotation.strip() # removes newline
        print(rotation)
        match = re.search(r'([A-Za-z])(\d+)', rotation)
        direction = match.group(1)
        number = int(match.group(2))
        print(f'Rotate {direction} {number} of times')
        if direction == 'L':
            curr_num = curr_num - number
        elif direction == 'R':
            curr_num = curr_num + number
        curr_num = limit_number(curr_num)
        print(f'Current number is {curr_num}')
        if not curr_num:
            pwd += 1

print('Password: ', pwd)
