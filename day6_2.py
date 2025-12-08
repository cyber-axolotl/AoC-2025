import re
import numpy as np
from scipy import signal
from matplotlib import pyplot as plt

# opening and reading input file
with open("day6_input.txt", "r") as file:
    # initialize vars
    elements = []
    for idx, line in enumerate(file):
        line = line.replace('\n','')
        elements.append(line)

    # expand with whitespaces
    n_spaces = max([len(line) for line in elements])
    elements = [line + ' '*(n_spaces-len(line)) for line in elements]
    # separate the problems
    elements = [[elements[j][i] for j in range(len(elements))] for i in range(len(elements[0]))]
    #print(elements)
    problems = []
    temp = []
    for col in elements:
        if all([row == ' ' for row in col]):
            problems.append(temp)
            temp = []
        else:
            temp.append(col)
    # do not skip last one
    problems.append(temp)

    total = 0
    for problem in problems:
        #find operation
        for col in problem:
            if '+' in col[-1]:
                op = '+'
                subtotal = 0
            elif '*' in col[-1]:
                op = '*'
                subtotal = 1

        for col in problem:
            number = ''
            for c in col[:-1]:
                if c.split():
                    number += c
            if op == '+':
                subtotal += int(number)
            elif op == '*':
                subtotal *= int(number)

        total += subtotal
        #print('Problem : ', problem)
        #print('Operation: ', op)
        #print('Subtotal: ', subtotal)

    print('Total: ', total)