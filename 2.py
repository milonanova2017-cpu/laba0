from functools import *
import time
import sys
start_time = time.time()
@lru_cache(None)
def calc_fib(n):
    if (n <= 1):
        return n
    return calc_fib(n - 1) + calc_fib(n - 2)
for n in range(350):
    calc_fib(n)
n = open('input.txt').readline()
n = int(n)

print(calc_fib(n))
end_time = time.time()
final =end_time-start_time
print(f'время {final}')
print(sys.getsizeof(calc_fib(n)))
