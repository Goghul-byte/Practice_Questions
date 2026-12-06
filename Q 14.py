t=int(input())
for _ in range(t):
    old=input().strip()
    s=list(old)
    i=len(s)-2
    while i>=0 and s[i]>=s[i+1]:
        i-=1
    if i<0:
        print("NO UPGRADE")
    else:
        j=len(s)-1
        while s[j]<=s[i]:
            j-=1
        s[i],s[j]=s[j],s[i]
        s[i+1:]=sorted(s[i+1:])
        new="".join(s)
        print(new,int(new)-int(old))
