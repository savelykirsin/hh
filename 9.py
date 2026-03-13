f = open('9.txt')
otvet = 0
for s in f:
    zamet = 0
    zametn = 0
    m = [int(x) for x in s.split()]
    sr = sum(m)/8
    for ch in m:
        if ch>sr:
            if ch%2==0:
                zamet+=1
            else:
                zametn+=1
    sumn = sum([int(x) for x in m if x%2!=0])
    sumch = sum([int(x) for x in m if x%2==0])
    if zamet<zametn:
        if sumch>sumn:
            otvet+=1
print(otvet)



