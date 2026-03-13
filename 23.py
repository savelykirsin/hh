def f(a,m):
    if a>m or a==17:
        return 0
    if a == m:
        return 1
    else:
        return f(a+1,m)+f(a*2,m)
print(f(1,10)*f(10,21))