from ipaddress import  *
elns = []
for i in range(15,21):
    ip_net = ip_network(f'145.46.8.250/{i}',0)
    for ip_add in ip_net:
            els = bin(int(ip_add))[2:]
            elns.append(els.count('1'))
            if els.count('1') == 23:
                print(ip_add)
print(set(elns))