#регулярное вырадение
# from re import *
# for i in range(100000000,123460000):
#     pattern = r'12345\d7\d8$'
#     if match(pattern,str(i)) and i%23 == 0:
#         print(i,i//23)
from re import *
for i in range(100000000,1000000000):
    pattern= r'6\d1\d{0,3}89\d{0,3}3'
    if match(pattern,str(i)) and i%9341==0:
        print(i)