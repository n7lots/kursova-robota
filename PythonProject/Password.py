import random, string


def g_password() -> str:
    a = string.ascii_letters
    l = random.randint(16, 17)
    res = ''
    for j in range(l):
        res += random.choice(a)
    return res