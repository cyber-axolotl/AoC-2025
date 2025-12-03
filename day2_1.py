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
    invalid_ids = [id for id in ids if not len(str(id)) % 2 and all([str(id)[i] == str(id)[int(len(str(id))/2)+i] for i in range(0,int(len(str(id))/2))])]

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