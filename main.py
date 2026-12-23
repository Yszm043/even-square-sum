import sys
print(sum(n*n for n in map(int, sys.stdin.buffer.read().split()) if n % 2 == 0))
