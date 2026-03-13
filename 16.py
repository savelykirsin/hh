g = [0]*16000
f = [0]*16000
for i in range(len(g)):
    if i<10:
        g[i]=2*i
    else:
        g[i]=g[i-2]+1



print(2*(g[15545]+8))
