import math

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

def find_primes(start, end, stop_flag=None):
    # find number
    primes = []
    for num in range(start, end):
        if stop_flag and stop_flag.is_set():
            print(f"stop counting on {num}")
            break
        if is_prime(num):
            primes.append(num)
    return primes

def heavy_computation(iterations, stop_flag=None):
    result = 0
    for i in range(iterations):
        if stop_flag and stop_flag.is_set():
            print(f"stop Heavy proccess on {i}")
            break
        result += math.sqrt(i) * math.sin(i)
    return result
