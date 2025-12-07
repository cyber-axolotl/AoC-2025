import re
import numpy as np
from scipy import signal
from matplotlib import pyplot as plt

def find_overlap(range1, range2):
    """
    Returns overlapping range and list of ranges with overlap removed

    :param range1: first range as int tuple (a, b)
    :param range2: second range as int tuple (c, d)
    :return: a tuple with overlap range and a list of ranges as tuples representing
             range1 without the overlap
    """
    # range1 and range2 must be non-empty
    if range1:
        if range2:
            start = max(min(range1), min(range2))
            end = min(max(range1), max(range2))
            if start <= end:
                overlap = [start, end]
                # Overlap range and list of non-overlapping ranges of range1
                sub_range1 = []
                sub_range2 = []
                if min(range1) <= start-1:
                    sub_range1 = [min(range1), start-1]
                if end+1 <= max(range1):
                    sub_range2 = [end+1, max(range1)]
                return overlap, [sub_range1, sub_range2]
        return [], [range1, []] # No overlap
    return [], [[], []] # No overlap



# opening and reading input file
with open("day5_input.txt", "r") as file:
    # initialize vars
    fresh_id_ranges = []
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
                break

    # Initialize vars
    n_fresh_ids = 0
    unique_fresh_id_ranges = fresh_id_ranges
    idx = 0
    # for each range, check if it overlaps with another range
    while idx < len(unique_fresh_id_ranges):
        print('Current idx = ', idx)
        #print('Unique fresh id ranges: ', unique_fresh_id_ranges)
        fresh_id_range1 = unique_fresh_id_ranges[idx]
        print('--- Checking range ', fresh_id_range1, ' ---')
        unique_id_range = True
        # compare with the other ones, but skip comparison for the last range
        if idx < (len(unique_fresh_id_ranges)-1):
            idx2 = idx+1
            while idx2 < len(unique_fresh_id_ranges):
                #print('Current idx2 = ', idx2)
                fresh_id_range2 = unique_fresh_id_ranges[idx2]
                #print('fresh_id_range2: ', fresh_id_range2)
                # remove the overlapping part by breaking fresh_id_range1 in two ranges if necessary
                overlap, [sub_range1, sub_range2] = find_overlap(fresh_id_range1, fresh_id_range2)
                if overlap:
                    #print('It overlaps with ', fresh_id_range2)
                    unique_id_range = False
                    unique_fresh_id_ranges.pop(idx)
                    print('Removed range ', fresh_id_range1)
                    if sub_range1:
                        unique_fresh_id_ranges.append(sub_range1)
                        print('Appended', sub_range1)
                    # append only if it is not empty
                    if sub_range2:
                        unique_fresh_id_ranges.append(sub_range2)
                        print('Appended', sub_range2)
                    # comparison is ended since element has been removed, exit the loop
                    break
                idx2 += 1
        # if there are no overlaps with other ranges then we can move on
        if unique_id_range:
            print('...It is unique now!!! :-D')
            idx += 1
    print('Unique fresh id ranges: ', unique_fresh_id_ranges)
    print('Number of considered fresh ids: ', sum([len(range(min(unique_fresh_id_range), max(unique_fresh_id_range)+1)) for unique_fresh_id_range in unique_fresh_id_ranges]))

    # start from the range with minimum lower boundary
    # loop until we have used all the ranges
    # for the range considered, find the
