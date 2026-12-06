p=int(input())
n=int(input())
a=input().split()
seen=[]
last=""
longest=a[0]
for i in range(n):
    w=a[i]
    x=w.lower()
    if len(w)<3:
        reason="TOO SHORT"
    elif last and x[0]!=last[-1]:
        reason="WRONG START"
    elif x in seen:
        reason="REPEATED"
    else:
        reason=""
    if reason:
        print(f"Player {i%p+1} loses at turn {i+1}: {reason}")
        break
    seen.append(x)
    last=x
    if len(w)>len(longest):
        longest=w
else:
    print("No one lost. Longest word:",longest)
