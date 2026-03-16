import re
cnt=0
f = open('101.txt',encoding='utf-8').read()

pattern = r'\b[a-zA-Zа-яА-ЯёЁ]{3}\b'
cnt+=len(re.findall(pattern,f))
print(cnt)