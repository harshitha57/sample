def solve(i,curr):
    if i==n:
        return 1
    skip=solve(i+1,curr)
    include=0
    if curr+arr[i]<k:
        temp=curr+arr[i]
        include=solve(i+1,temp)
    return skip+include
arr=list(map(int,input().split()))
k=int(input())
n=len(arr)
invalid=solve(0,0)
total=2**n
valid=total-(2*invalid)
if valid<0:
    print(0)
else:
    print(valid)
