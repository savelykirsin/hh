cnt=0
sm=0
x=int(input())
while x!=0:

    if x%8==0:
        sm+=x
        cnt+=1
    x = int(input())
if cnt==0:
    print('NO')
else:
    print(round(sm/cnt, 1))
