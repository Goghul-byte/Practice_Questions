r,s=map(int,input().split())
n=int(input())
hall=[["."]*s for _ in range(r)]
for _ in range(n):
    c=input().split()
    if c[0]=="BOOK":
        row=ord(c[1])-65
        start=int(c[2])-1
        count=int(c[3])
        free=True
        if row<0 or row>=r or start<0 or count<=0 or start+count>s:
            free=False
        else:
            for i in range(start,start+count):
                if hall[row][i]=="X":
                    free=False
        if free:
            for i in range(start,start+count):
                hall[row][i]="X"
            print(f"BOOKED {c[1]}{start+1} to {c[1]}{start+count}")
        else:
            print("FAILED")
    else:
        count=int(c[1])
        found=False
        if count>0 and count<=s:
            for row in range(r):
                for start in range(s-count+1):
                    free=True
                    for i in range(start,start+count):
                        if hall[row][i]=="X":
                            free=False
                    if free:
                        for i in range(start,start+count):
                            hall[row][i]="X"
                        name=chr(row+65)
                        print(f"BEST {name}{start+1} to {name}{start+count}")
                        found=True
                        break
                if found:
                    break
        if not found:
            print("HOUSEFULL")
for i in range(r):
    print(chr(i+65),"".join(hall[i]))
