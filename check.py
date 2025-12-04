# import math
# def lcm(a, b):
#     return a // math.gcd(a, b) * b

# arr = list(map(int, input().split()))
# res = arr[0]
# for x in arr:
#     res = lcm(res, x)
# print(f"the lcm of the given numbers is: {res}")



    _, spf = linear_sieve(n)
    factor = factorize(n, spf)

    freq = Counter(factor)

    divisor = [1]

    for p, exp in freq.items():
        current = []
        for d in divisor:
            for e in range(1, exp + 1):
                current.append(d*(p ** e))
        divisor += current
    
    return sorted(divisor)