n=int(input())
inside={}
collected=0
for _ in range(n):
    action,car,time=input().split()
    h,m=map(int,time.split(':'))
    now=h*60+m
    if action=="IN":
        if car in inside:
            print(car,"ALREADY INSIDE")
        else:
            inside[car]=now
    elif car not in inside:
        print(car,"NOT FOUND")
    else:
        stay=now-inside[car]
        fee=20 if stay<=60 else 20+((stay-1)//60)*10
        print(f"{car} paid {fee} for {stay} min")
        collected+=fee
        del inside[car]
print("Still inside:",len(inside))
print("Collected:",collected)
