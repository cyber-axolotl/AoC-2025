import re
import numpy as np
from scipy import signal
from matplotlib import pyplot as plt

# opening and reading input file
with open("day6_input.txt", "r") as file:
    # initialize vars
    elements = []
    for idx, line in enumerate(file):
        elements.append(line.strip().split())

    # get number matrix and transpose
    nums = elements[:-1]
    nums = [[int(nums[j][i]) for j in range(len(nums))] for i in range(len(nums[0]))]
    ops = elements[-1]
    total = 0
    for idx, col in enumerate(nums):
        if ops[idx] == '+':
            subtotal = 0
        else:
            subtotal = 1
        for num in col:
            if ops[idx] == '+':
                subtotal += num
            else:
                subtotal *= num
        total += subtotal
    print('Total = ', total)
