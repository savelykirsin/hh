f = open('1717.txt')
m = []
otvet = []
minim = 100000
for x in f:
    m.append(int(x))
for y in m:
    if  str(y)[-1] == '3':
        if y<minim:
            minim = y
for i in range(len(m)-1):
    if str(min(m[i],m[i+1]))[-1] == '3':
        if m[i]**2+m[i+1]**2<minim**2:
            otvet.append(m[i]**2+m[i+1]**2)

print(len(otvet),max(otvet))


