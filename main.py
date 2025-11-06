#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minimumDistances' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY a as parameter.
#


def minimumDistances(a: list[int]):
    # Write your code here
    dist = []
    dicts = {}
    for index, num in enumerate(a):
        if num not in dicts:
            dicts[num] = index
            continue
        dist.append(abs(dicts[num] - index))
    min_dist = -1
    if len(dist) > 0:
        min_dist = min(dist)
    return min_dist


if __name__ == "__main__":
    fptr = open("output.txt", "w")

    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    result = minimumDistances(a)

    fptr.write(str(result) + "\n")

    fptr.close()
