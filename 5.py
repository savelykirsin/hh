for i in range(1000,10000):
    x1 = int(str(i)[0])+int(str(i)[1])
    x2 = int(str(i)[2])+int(str(i)[3])
    r = int(str(min(x1,x2))+str(max(x1,x2)))
    if r == 117:
        print(str(i)[0],str(i)[1],str(i)[2],str(i)[3])
        print(x1)
        print(x2)
