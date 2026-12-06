a=input().split()
over=1
balls=0
runs=0
total=0
wickets=0
for x in a:
    if x=="Wd" or x=="Nb":
        runs+=1
        total+=1
    else:
        balls+=1
        if x=="W":
            wickets+=1
        else:
            runs+=int(x)
            total+=int(x)
    if balls==6:
        print(f"Over {over}: {runs} runs, Score {total}/{wickets}")
        over+=1
        balls=0
        runs=0
if balls>0 or runs>0:
    print(f"Over {over} ({balls} balls): {runs} runs, Score {total}/{wickets}")
