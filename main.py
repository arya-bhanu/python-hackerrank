def migratoryBirds(arr):
    # Write your code here
    dict = {}
    min = None
    for i in arr:
        if i in dict:
            curr = dict[i]
            dict[i] = curr + 1
        else:
            dict[i] = 1
        if min is None:
            min = i
        else:
            if dict[i] > dict[min]:
                min = i
            elif dict[i] == dict[min]:
                if i < min:
                    min = i
    return min


print(migratoryBirds([1, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4]))
