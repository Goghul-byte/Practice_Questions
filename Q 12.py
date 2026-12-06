n=int(input())
a=input().split()
last={}
left=0
best=0
start=0
for i in range(n):
    x=a[i].lower()
    if x in last and last[x]>=left:
        left=last[x]+1
    last[x]=i
    if i-left+1>best:
        best=i-left+1
        start=left
print(best)
print(" ".join(a[start:start+best]))
