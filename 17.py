f = open('1_17.txt')
a = []
otv = []
maxm =0
for s in f:
    a.append(int(s))
for j in a:
    if j<100 and j>10:
        if j>maxm:
            maxm = j
for i in range(len(a)-1):
    if (a[i]>9 and a[i]<100 and (a[i+1]>99 or a[i+1]<10)) or (a[i+1]>9 and a[i+1]<100 and (a[i]>99 or a[i]<10)):
            if (a[i+1]+a[i])%maxm==0:
                otv.append(a[i+1]+a[i])

print(len(otv),max(otv))
print(maxm)

