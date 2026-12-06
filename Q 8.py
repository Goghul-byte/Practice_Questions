n=int(input())
a=list(map(int,input().split()))
best=1
length=1
start=1
best_start=1
for i in range(1,n):
    if a[i]>a[i-1]:
        length+=1
    else:
        length=1
        start=i+1
    if length>best:
        best=length
        best_start=start
print(best,best_start)
