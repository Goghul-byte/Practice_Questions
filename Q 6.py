keys={"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
table={}
for k in keys:
    for i in range(len(keys[k])):
        table[keys[k][i]]=k*(i+1)
s=input().lower()
a=[]
total=0
last=""
for ch in s:
    if ch==" ":
        code="0"
        key=""
    else:
        code=table[ch]
        key=code[0]
        if key==last:
            total+=2
    a.append(code)
    total+=len(code)
    last=key
print(" ".join(a))
print(total)
