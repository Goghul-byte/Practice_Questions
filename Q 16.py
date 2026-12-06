n=int(input())
total=0
for _ in range(n):
    name,a,b=input().split()
    a=int(a)
    b=int(b)
    if b<a:
        print(name+": INVALID")
    else:
        days=b-a
        if days<=14:
            fine=0
        elif days<=21:
            fine=(days-14)*2
        else:
            fine=14+(days-21)*5
        fine=min(fine,100)
        total+=fine
        print(f"{name}: {days} days, fine {fine}")
print("Collected:",total)
