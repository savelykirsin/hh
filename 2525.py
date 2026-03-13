def prime(u):
    for j in range(2,int(u**0.5)+1):
        if u%j==0:
            return 0
    return True
def divs(n):
    divs=[]
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            if prime(i)==True:
                divs.append(i)
            if prime(n//i):
                divs.append(n//i)
    if len(divs)>0:
        return max(divs)
    else:
        return 0
k=0
for ch in range(1_750_001,1_780_001):

    m = divs(ch)
    if m<15000 and m%10==7:
        print(ch,m)
        k+=1
    if k ==5:
        break
