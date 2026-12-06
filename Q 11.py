n,b=map(int,input().split())
a=list(map(int,input().split()))
count={0:1}
first={0:0}
p=0
ways=0
longest=0
for i in range(n):
    p+=a[i]
    need=p-b
    if need in count:
        ways+=count[need]
        longest=max(longest,i+1-first[need])
    if p not in count:
        count[p]=0
        first[p]=i+1
    count[p]+=1
if ways==0:
    print("NO STREAK")
else:
    print(ways,longest)
