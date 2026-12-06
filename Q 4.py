d,m=input().split('/')
d=int(d)
m=int(m)
days=[31,28,31,30,31,30,31,31,30,31,30,31]
week=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
if m<1 or m>12 or d<1 or d>days[m-1]:
    print("Invalid Date")
else:
    n=sum(days[:m-1])+d
    day=week[(n+2)%7]
    status="Holiday" if day in ["Saturday","Sunday"] else "Working"
    print(day,"Day",n,status)
