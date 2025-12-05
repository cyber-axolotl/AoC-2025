import re
import numpy as np
from scipy import signal

# opening and reading joltages file
with open("day4_input.txt", "r") as file:
    matrix = []
    # read each line
    for row in file:
        row = row.strip()
        matrix.append(row)
    # build a binary matrix
    bin_matrix = [[int(c=='@') for c in row] for row in matrix]
    bin_matrix = np.array(bin_matrix)
    # define the kernel, in this case a 3x3 of 1s
    kernel = np.ones((3,3))
    kernel[1][1]=0
    # convolve the matrix
    # mask the 0 positions with 0
    conv_matrix = signal.convolve2d(bin_matrix, kernel, mode='same', fillvalue=0)
    zero_mask = (bin_matrix == 0)
    conv_matrix = np.where(zero_mask, 0, conv_matrix)
    #print('Convolved matrix: \n', conv_matrix)
    print('Convolved size: ', conv_matrix.shape)
    # find how many rolls can be accessed by the forklift
    # use 2d convolution and a mask as well for the 0s
    limit = 4
    limit_ok_matrix = (conv_matrix < limit) & (conv_matrix > 0) | (conv_matrix == 0) & (bin_matrix == 1)
    limit_ok_matrix = limit_ok_matrix.astype(int)
    rolls_to_be_removed = limit_ok_matrix.sum()
    #print('Matrix of rolls which can be accessed by the forklifts: \n', limit_ok_matrix)
    print('Number of rolls which can be accessed by the forklift: ', limit_ok_matrix.sum())