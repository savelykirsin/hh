def prime(s):
    for x in range(1,int(s**0.5)+1):
        if s%x==0:
            return 0
    else:
        return 1

def divs(m):
    div = []
    for i in range(1,int(m**0.5)+1):
        if m%i==0:
            if prime(i) == 1:
                div.append(i)
                if prime(m//i) == 1:
                    div.append(m//i)
    return div
for j in range(1_825_001,1_826_000):
    m = divs(j)
    if len(m) == 0:
        mx = 0
    else:
        mx = max(m)
    if mx<=25000 and mx%10==3:
        print(j,m)


