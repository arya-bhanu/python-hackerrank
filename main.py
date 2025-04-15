# non opt solution

def swap_case(s):
    res = []
    for i in s:
        if i == i.lower():
            res.append(i.upper())
        else:
            res.append(i.lower())
    return ''.join(res)


print(swap_case("PyHtoN"))
