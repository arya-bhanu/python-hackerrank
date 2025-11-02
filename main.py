#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'viralAdvertising' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER n as parameter.
#


def viralAdvertising(n):
    shared = 5
    liked = 0
    cum = 0
    for i in range(n):
        total_like_day = shared // 2
        shared = total_like_day * 3
        cum += total_like_day
    return cum
    # Write your code here


if __name__ == "__main__":
    fptr = open("output.txt", "w")

    n = int(input().strip())

    result = viralAdvertising(n)

    fptr.write(str(result) + "\n")

    fptr.close()
