#регулярное вырадение
# from re import *
# for i in range(100000000,123460000):
#     pattern = r'12345\d7\d8$'
#     if match(pattern,str(i)) and i%23 == 0:
#         print(i,i//23)
# from re import *
# for i in range(317,10**8+1,317):
#     pattern = r'12\d\d1\d{0,2}56'
#     if match(pattern,str(i)) and i%317==0 and i%100==56:
#         print(i,i//317)
from re import *
from math import *

for  j in range(10**8,2*10**8):
    pattern = r'\d\d{0,4}34\d{0,4}49'
    if match(pattern,str(j)) and (len([ int(x) for x in range(2,ceil(j**0.5))  if j%x==0])==1)and (j**0.5)%1==0:
        print(j)
