import re


# opening and reading joltages file
with open("day3_input.txt", "r") as file:
    # define the pattern
    pattern = re.compile(r'(\d)')
    banks = []
    # read lines
    for line in file:
        line = line.strip()
        banks.append(pattern.findall(line))
    # flatten the nested list
    joultages = [item for sublist in banks for item in sublist]
    # find maximum joultage for the bank
    max_joultages = []
    for bank in banks:
        max_bank = max(bank)
        max_bank_idxs = [i for i, val in enumerate(bank) if val == max_bank]
        # if there is > 1 occurence of the max then use max twice
        if len(max_bank_idxs) > 1:
            #print('More than one max within the bank at:')
            max_joultages.append(int(max_bank + max_bank))
        else:
            # find the second max
            #print('Only one max within the bank. Find second max.')
            max_bank_idx = max_bank_idxs[0]
            if max_bank_idx == (len(bank)-1):
                # take second max is at the left of the first max
                max_joultages.append(int(max(bank[:max_bank_idx]) + max_bank))
            else:
                # take second max is at the right of the first max
                max_joultages.append(int(max_bank + max(bank[max_bank_idx+1:])))

    print('Total output joultage = ', sum(max_joultages))