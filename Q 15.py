a=input().upper().split()
menu={"T":["Tea",10],"C":["Coffee",15],"S":["Samosa",12],"V":["Vada",8],"P":["Puff",20]}
qty={"T":0,"C":0,"S":0,"V":0,"P":0}
invalid=0
for x in a:
    if x in qty:
        qty[x]+=1
    else:
        invalid+=1
total=0
for x in qty:
    if qty[x]>0:
        amount=qty[x]*menu[x][1]
        total+=amount
        print(menu[x][0],"x",qty[x],"=",amount)
print("Invalid codes:",invalid)
print("Total:",total)
