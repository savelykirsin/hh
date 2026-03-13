f = open('999.txt')
#9527
stroks = []
goodstr=0
for s in f:
    m = [int(x) for x in s.split()]
    stroks.append(m)
for s1 in stroks:
    otv = 0
    for z in s1:
        cnt = 0
        if s1.count(z) == 1:
            ind = s1.index(z)
            for stroka in stroks:
                if stroka[ind]==z:
                    cnt+=1
        if cnt>150:
            otv +=1
    if otv>=5:
        goodstr+=1
print(goodstr)
