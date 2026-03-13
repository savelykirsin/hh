progs = {
    (' ',0): (' ',-1,1),
    (' ',0): (' ',2,1),
    (1,1): (0,2,1),
    (0,1): (1,-1,1)

}
def mt(s):
    s = list(" "+s+" ")
    q = 0
    i = -1
    while True:
        cmd = progs(i,q)
        s[0] = cmd[0]
        if cmd[1]==2:
            break
        s[1]+=cmd[1]
        q = cmd[2]
    return "".join(s)

