def Del(n,m):
    return n%m==0
#условие
for a in range(1,1000):
    a_pod = True
    for x in range(1,10000):
        if (Del(120, a) and (Del(x, 36) <= ((not Del(x, a)) <= (not Del(x, 45))))) == False:
            a_pod = False
            break
    if a_pod == True:
        print(a)

