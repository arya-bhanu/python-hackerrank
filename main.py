#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'repeatedString' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. STRING s
#  2. LONG_INTEGER n
#


def repeatedString(s: str, n: int):
    count = 0
    countAPerWords = 0
    for charS in s:
        if charS == "a":
            countAPerWords += 1

    # Write your code here
    floored = n // len(s)
    remainder = n % len(s)
    count += floored * countAPerWords
    sRemainder = s[:remainder]
    for charS in sRemainder:
        if charS == "a":
            count += 1
    return count


if __name__ == "__main__":
    fptr = open("output.txt", "w")

    s = input()

    n = int(input().strip())

    result = repeatedString(s, n)

    fptr.write(str(result) + "\n")

    fptr.close()
