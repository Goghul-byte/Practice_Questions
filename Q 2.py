s=input().strip()
length=0
best=0
start=0
best_start=0
for i in range(len(s)):
    if s[i]=='0':
        if length==0:
            start=i+1
        length+=1
        if length>best:
            best=length
            best_start=start
    else:
        length=0
if best==0:
    print("ALL LIT")
else:
    print(best,best_start)
