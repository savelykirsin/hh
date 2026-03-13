for i in range(3,1000):
    k = bin(i)[2:]
    k = k+k[-2]
    k = k+k[1]
    r = int(k,2)
    if r>150:
        print(i)