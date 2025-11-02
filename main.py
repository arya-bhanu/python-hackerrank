#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'aVeryBigSum' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts LONG_INTEGER_ARRAY ar as parameter.
#


def jumpingOnClouds(c: list[int]):
    maxJump = 0
    i = 0
    while i < len(c):
        jump = i + 2
        if jump < len(c) and c[jump] == 0:
            maxJump += 1
            i += 2
            continue
        jump -= 1
        if jump < len(c):
            maxJump += 1
        i += 1
    return maxJump
    # Write your code here


if __name__ == "__main__":
    fptr = open("output.txt", "w")

    n = int(input().strip())

    c = list(map(int, input().rstrip().split()))

    result = jumpingOnClouds(c)

    fptr.write(str(result) + "\n")

    fptr.close()
