n=int(input())
a={}
for _ in range(n):
    c=input().split()
    cmd=c[0]
    name=c[1]
    if cmd=="OPEN":
        amount=int(c[2])
        if name in a or amount<500:
            print(name,"CANNOT OPEN")
        else:
            a[name]=amount
            print(name,"OPENED",amount)
    elif cmd=="DEPOSIT":
        amount=int(c[2])
        if name not in a:
            print(name,"NO ACCOUNT")
        else:
            a[name]+=amount
            print(name,"BALANCE",a[name])
    elif cmd=="WITHDRAW":
        amount=int(c[2])
        if name not in a:
            print(name,"NO ACCOUNT")
        elif a[name]-amount<500:
            print(name,"INSUFFICIENT")
        else:
            a[name]-=amount
            print(name,"BALANCE",a[name])
    else:
        other=c[2]
        amount=int(c[3])
        missing=False
        if name not in a:
            print(name,"NO ACCOUNT")
            missing=True
        if other not in a:
            print(other,"NO ACCOUNT")
            missing=True
        if missing:
            continue
        if a[name]-amount<500:
            print(name,"INSUFFICIENT")
        else:
            a[name]-=amount
            a[other]+=amount
            print(name,"SENT",amount,"TO",other)
for name in sorted(a):
    print(name,a[name])
