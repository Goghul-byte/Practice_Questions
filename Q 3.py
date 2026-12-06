t=int(input())
for _ in range(t):
    x=int(input())
    distance=0
    while True:
        x=(x+1)%1000000
        distance+=1
        s=str(x).zfill(6)
        ok=True
        for i in range(3):
            if s[i]!=s[5-i]:
                ok=False
        if ok:
            print(s,distance)
            break
