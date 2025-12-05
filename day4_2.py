import re
import numpy as np
from scipy import signal
from matplotlib import pyplot as plt

def print_matrix(matrix):
    for row in matrix:
        for el in row:
            print(f'{el}, ')
        print()

# opening and reading input file
with open("day4_input.txt", "r") as file:
    matrix = []
    # read each line
    for row in file:
        row = row.strip()
        matrix.append(row)
    # build a binary matrix of 1s and 0s
    bin_matrix = [[int(c=='@') for c in row] for row in matrix]
    bin_matrix = np.array(bin_matrix)
    #print('Initial state: \n')
    #print_matrix(bin_matrix)
    plt.ion()
    fig, ax = plt.subplots()
    img = ax.imshow(bin_matrix, cmap='jet', interpolation='nearest')
    plt.colorbar(img, label='1 = rolls')
    #ax.set_xticks(range(bin_matrix.shape[1]))
    #ax.set_yticks(range(bin_matrix.shape[0]))
    ax.grid(False)
    plt.show()

    # define the kernel, in this case a 3x3 of 1s
    # and remove the center
    kernel = np.ones((3,3))
    kernel[1][1] = 0
    #print('Kernel: \n', kernel)
    total_rolls_removed = 0
    rolls_removed = -1 # just to start looking for rolls
    while rolls_removed:
        # convolve the matrix
        # mask the 0 positions with 0
        conv_matrix = signal.convolve2d(bin_matrix, kernel, mode='same', fillvalue=0)
        zero_mask = (bin_matrix == 0)
        conv_matrix = np.where(zero_mask, 0, conv_matrix)
        # find where the rolls to be removed are located
        # consider that a convolution can lead to 0 for a single isolated roll as well
        limit = 4
        limit_ok_matrix = (conv_matrix < limit) & (conv_matrix > 0) | (conv_matrix == 0) & (bin_matrix == 1)
        # remove the rolls from bin_matrix
        #bin_matrix = np.where(limit_ok_matrix, 0, bin_matrix)
        bin_matrix[limit_ok_matrix] = 0
        img.set_data(bin_matrix)
        plt.draw()
        plt.pause(0.2)
        rolls_removed = limit_ok_matrix.astype(int).sum(dtype=int)
        #print('Remove %d rolls:\n' %rolls_removed)
        #print_matrix(bin_matrix)
        total_rolls_removed += rolls_removed
    print('In total %d rolls were removed.' %total_rolls_removed)