def prime(n):
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
prost = []
for i in range(2,int(110_300_000**0.5)+1):
    if prime(i)==True:
        prost.append(i)
print(prost)
n = 110_300_000
for x in prost:
    if n%x==0:
        print(x)