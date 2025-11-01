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


def sockMerchant(n, ar):
    # Write your code here
    setsSocks = {}
    totalPair = 0

    for sock in ar:
        if sock not in setsSocks:
            setsSocks[sock] = 1
            continue
        val = setsSocks[sock]
        val += 1
        setsSocks[sock] = val

    for val in setsSocks.values():
        totalPair += val // 2

    return totalPair


if __name__ == "__main__":
    fptr = open("output.txt", "w")

    n = int(input().strip())

    ar = list(map(int, input().rstrip().split()))

    result = sockMerchant(n, ar)

    fptr.write(str(result) + "\n")

    fptr.close()
