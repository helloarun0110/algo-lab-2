def modpow(a, b, mod):
    res = 1
    a %= mod
    while b:
        if b & 1:
            res = (res * a) % mod
        a = (a * a) % mod
        b >>= 1
    return res

def modinv(a, mod):
    return modpow(a, mod-2, mod)   


import math

def lcm(a, b):
    return (a // math.gcd(a, b)) * b


def linear_sieve(n):
    spf = [0] * (n + 1)
    primes = []

    for i in range(2, n + 1):
        if spf[i] == 0:
            spf[i] = i                # FIXED
            primes.append(i)

        for p in primes:
            if p > spf[i] or i * p > n:
                break
            spf[i * p] = p

    return primes, spf


def factorize(x, spf):
    factors = []
    while x > 1:
        factors.append(spf[x])
        x //= spf[x]
    return factors


from collections import Counter

def num_divisors(n):
    _, spf = linear_sieve(n)
    factor = factorize(n, spf)
    freq = Counter(factor)
    res = 1
    for x in freq.values():
        res *= (x + 1)
    return res


print(num_divisors(24))




def phi(n):
    _, spf = linear_sieve(n)
    dis_factor = set(factorize(n, spf))
    res = n

    for p in dis_factor:
        res -= res // p
    return res



def coprime(n):
    _, spf = linear_sieve(n)
    dis_prime = set(factorize(n, spf))
    res = []

    for x in range(1, n + 1):
        for p in dis_prime:
            if x % p == 0:
                break
        else:
            res.append(x)
    
    return res


import math

def coprime_gcd(n):
    return [x for x in range(1, n + 1) if math.gcd(x, n) == 1]





def get_divisor(n):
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