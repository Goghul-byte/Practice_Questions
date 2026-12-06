n=int(input())
topper="none"
high=-1
for _ in range(n):
    a=input().split()
    name=a[0]
    marks=list(map(int,a[1:]))
    failed=[]
    for i in range(5):
        if marks[i]<35:
            failed.append(i)
    grace=False
    if len(failed)==1 and marks[failed[0]]>=30:
        marks[failed[0]]=35
        grace=True
    total=sum(marks)
    if len(failed)==0 or grace:
        print(f"{name}: Total {total}, PASS"+(" (Grace)" if grace else ""))
        if total>high:
            high=total
            topper=name
    else:
        print(f"{name}: Total {total}, FAIL")
print("Topper:",topper)
