import re
import numpy as np
from scipy import signal
from matplotlib import pyplot as plt

def is_fresh(id, fresh_id_range):
    """
    Determines if an ingredient is fresh or not

    :param id: ingredient id (int)
    :param fresh_id_range: min and max of the range as tuple of int
    """

    return (id >= fresh_id_range[0] and id <= fresh_id_range[1])

# opening and reading input file
with open("day5_input.txt", "r") as file:
    # initialize vars
    fresh_id_ranges = []
    spoiled_ids = []
    available_ids = []
    blank_line_found = False
    for idx, line in enumerate(file):
        line = line.strip()
        #print(f'Line at idx {idx}: ', line)
        if not line:
            print('Blank line found at idx ', idx)
            blank_line_found = True
            pass
        else:
            if not blank_line_found:
                fresh_id_ranges.append([int(number) for number in line.split('-')])
            else:
                available_ids.append(int(line))
    # Find the spoiled ingredients
    for id in available_ids:
        fresh = False
        for fresh_id_range in fresh_id_ranges:
            # if it is fresh then we move to next id
            if is_fresh(id, fresh_id_range):
                print(f'ID {id} is fresh in range {fresh_id_range}')
                fresh = True
                break
        # if it is not fresh add it to the list
        if not fresh:
            spoiled_ids.append(id)

    n_fresh_ids = len(available_ids) - len(spoiled_ids)
    print('Number of available ids: ', len(available_ids))
    print('Number of fresh ids: ', n_fresh_ids)
    print('Number of spoiled ids: ', len(spoiled_ids))
