import time
start_time = time.time()
import sys
n = open('input.txt').readline()
n = int(n)
def fib_last_digit(n):
    if n == 0:
        return 0
    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, (a + b) % 10
    return b

print(fib_last_digit(n))
end_time = time.time()
final = end_time - start_time
print(f'время {final}')
print(sys.getsizeof(fib_last_digit(n)))
