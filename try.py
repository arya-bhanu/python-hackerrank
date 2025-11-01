def gcd(a, b):
    left = max(a, b)
    right = min(a, b)
    while right != 0:
        sisa = left % right
        left = right
        right = sisa
    return left


print(gcd(5, 7))
