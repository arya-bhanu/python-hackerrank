#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'equalizeArray' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY arr as parameter.
#


def equalizeArray(arr: list[int]):
    # Write your code here
    duplicate = {}
    maxnum = -1
    total = len(arr)
    for a in arr:
        if a not in duplicate:
            duplicate[a] = 1
            maxnum = a
            continue
        if a in duplicate:
            curr = duplicate[a]
            curr += 1
            duplicate[a] = curr
            if curr > duplicate[maxnum]:
                maxnum = a
    max = -1
    for k in duplicate:
        if duplicate[k] > max:
            max = duplicate[k]
    return total - max


if __name__ == "__main__":
    fptr = open("output.txt", "w")

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = equalizeArray(arr)

    fptr.write(str(result) + "\n")

    fptr.close()
