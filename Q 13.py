s=input().strip()
need=len(set(s))
seen={}
left=0
best=len(s)+1
start=0
for right in range(len(s)):
    x=s[right]
    seen[x]=seen.get(x,0)+1
    while len(seen)==need:
        if right-left+1<best:
            best=right-left+1
            start=left
        y=s[left]
        seen[y]-=1
        if seen[y]==0:
            del seen[y]
        left+=1
print(best,start+1)
print(s[start:start+best])
