import re
import copy

def find_max_joultage(bank, n_digits):
    """
    Find the max joultage within a bank

    :param bank: list of battery joultages (list of strings)
    :param n_digits: number of digit of the max joultage formed (int)
    """
    # initial values
    max_joultage = ''
    digits_left = n_digits
    max_bank_idx = len(bank)
    enough_space_left = False
    while digits_left:
        # continue looking for a maximum which allows enough
        # space for the other digits
        while not enough_space_left:
            max_bank = max(bank[:max_bank_idx])
            max_bank_idx = [i for i, val in enumerate(bank) if val == max_bank][0] # leftmost max
            enough_space_left = len([x for x in bank[max_bank_idx+1:]]) >= (digits_left-1)
        # update variables
        bank = bank[max_bank_idx+1:]
        max_bank_idx = len(bank)
        enough_space_left = False
        max_joultage += max_bank
        digits_left -=1
    return int(max_joultage)


# opening and reading joltages file
with open("day3_input.txt", "r") as file:
    # define the pattern
    pattern = re.compile(r'(\d)')
    banks = []
    # read lines
    for line in file:
        line = line.strip()
        banks.append(pattern.findall(line))
    # find maximum joultage for the bank
    total_output_joultage = 0
    n_digits = 12
    for bank in banks:
        max_joultage = find_max_joultage(bank, n_digits)
        print('Max joultage for the bank: ', max_joultage)
        total_output_joultage += max_joultage

    print('Total output joultage = ', total_output_joultage)