#!/bin/python3

import math
import os
import random
import re
import sys
from datetime import datetime, date, time, timedelta

#
# Complete the 'aVeryBigSum' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts LONG_INTEGER_ARRAY ar as parameter.
#


def dayOfProgrammer(year):
    daysoffset = 256
    months = {
        "01": 31,
        "02": 28,
        "03": 31,
        "04": 30,
        "05": 31,
        "06": 30,
        "07": 31,
        "08": 31,
        "09": 30,
        "10": 31,
        "11": 30,
        "12": 31,
    }
    isLeapYear = year % 4 == 0
    print(isLeapYear)
    if isLeapYear:
        months["02"] = 29
    countDays = 0
    lastMonth = "01"
    for key in months.keys():
        counter = countDays
        counter += months[key]
        if counter < 256:
            countDays += months[key]
        else:
            lastMonth = key
            break
    print(countDays)
    return f"{daysoffset - countDays}.{lastMonth}.{year}"


if __name__ == "__main__":
    fptr = open("output.txt", "w")

    year = int(input().strip())

    result = dayOfProgrammer(year)

    fptr.write(result + "\n")

    fptr.close()
