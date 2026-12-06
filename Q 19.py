balance=int(input())
n=int(input())
done=blocked=spent=0
for i in range(1,n+1):
    a,b,h=map(int,input().split())
    fare=10+abs(a-b)*2
    if 8<=h<=10 or 17<=h<=19:
        fare+=5
    if balance>=fare:
        balance-=fare
        spent+=fare
        done+=1
        print(f"Trip {i}: {fare} | Balance {balance}")
    else:
        blocked+=1
        print(f"Trip {i}: BLOCKED (need {fare}, have {balance})")
print(f"Done {done}, Blocked {blocked}, Spent {spent}")
