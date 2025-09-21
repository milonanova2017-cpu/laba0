import time
import sys
start_time = time.time()
a,b = open('input.txt').readline().split()
a,b = int(a),int(b)
end_time = time.time()
print(f'ввод a = {a}, b = {b}')
print(a+b)
print(a+b**2)
final =end_time-start_time
print(f'время {final}')
print(f'память {sys.getsizeof(a+b)}')
