def prime(n):
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return 0
    return True
def divs(n):
    divs=[]
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            if prime(i)==True:
                divs.append(i)
    return divs
print(divs(110_300_000))