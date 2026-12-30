import sys
A,B = map(int,sys.stdin.read().split(" "))
for i in range(A,B+1,2):
    print(i,end=' ')