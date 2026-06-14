import numpy as np

def convolve(image: np.array ,kernel: np.array, x,y):
    shape = kernel.shape
    output =0

    for m in range(shape[0]):
        for n in range(shape[1]):
            if n-y >=0 and m-x>=0:
                output += image[n-y][m-x]*kernel[-n][-m]

    return output






def convolution(image: np.array, kernel: np.array, padding = 1, stride =1):
    


    
