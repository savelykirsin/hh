def myrange(x,y,z):
    s = [x]
    while x<y:
        x+=z
        s.append(x)
    return s
p = myrange(10,15,0.5)
q = myrange(10,20,0.5)
r = myrange(5,15,0.5)
a = []
for x in myrange(1,10000,0.5):
    if ((x in a)<=(x in p)) != ((x in q)<=(x in r)):
        a.append(x)
print(a)
