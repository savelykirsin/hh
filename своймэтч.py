def Smatch(pattern, s):
    if s.startswith(pattern):
        return pattern
    return None