from dataclasses import dataclass
import re

def find_invalid_ids (id_range):
    """
    Find the invalid ids within an ID range
        :param: id_range as list of first ID and last ID (both string)
        :returns: list of invalid IDs
    """
    firstID = int(id_range[0])
    lastID = int(id_range[1])
    ids = list(range(firstID, lastID+1))

    # min repetitions is 2, maximum is number of digits
    min_reps = 2
    invalid_ids = []

    for id in ids:
        id_str = str(id)
        max_reps = len(id_str)
        # try to see if a part of the id is repeated
        for rep in range(min_reps, max_reps+1):
            if not len(id_str) % rep:
                num_len = int(len(id_str)/rep)
                # check if the string repeats itself
                if all([id_str[0:num_len] == id_str[num_len*i:num_len*(i+1)] for i in range(1, rep)]):
                    if id not in invalid_ids:
                        invalid_ids.append(id)
    return invalid_ids



# opening and reading instructions file
with open("day2_input.txt", "r") as file:
    # define the pattern
    pattern = re.compile(r'(\d+)-(\d+)')
    m_list = []
    # read lines
    for line in file:
        line = line.strip()
        m_list.append(pattern.findall(line))
    id_ranges = [id_range for m in m_list for id_range in m ]
    invalid_ids = [find_invalid_ids(id_range) for id_range in id_ranges]
    # flatten the list
    invalid_ids = [item for sublist in invalid_ids for item in sublist]
    print('Invalid IDs are: ', invalid_ids)
    print('Adding up all invalid IDs: ', sum(invalid_ids))