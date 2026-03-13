#регулярное вырадение
from re import *
for i in range(100000,1000000):
    pattern = r'[^13579][13579][^13579][13579][^13579][13579]$'
    pattern2 = r'[13579][^13579][13579][^13579][13579][^13579]$'
    if match(pattern,str(i)):
        print(i)
    elif match(pattern2,str(i)):
        print(i)
