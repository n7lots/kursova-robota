import random

def elgamal_encrypt(m):
    num_str = int.from_bytes(m.encode('utf-8'), 'big')
    x = random.randint(1, 1000)
    p = 467
    g = 2
    y = pow(2, x, p)
    k = random.randint(1, p - 2)
    c1 = pow(g, k, p)
    c2 = (num_str * pow(y, k, p)) % p
    return str(c1) + str(c2)


def elgamal():
    with open("username.txt", "r") as f:
        lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = elgamal_encrypt(lines[i]) + '\n'
    with open("username.txt", "w") as f:
        f.writelines(lines)

    with open("ask.txt", "r") as f:
        lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = elgamal_encrypt(lines[i]) + '\n'
    with open("ask.txt", "w") as f:
        f.writelines(lines)

    with open("password.txt", "r") as f:
        lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = elgamal_encrypt(lines[i]) + '\n'
    with open("password.txt", "w") as f:
        f.writelines(lines)

    with open("law.txt", "r") as f:
        lines = f.readlines()
    for i in range(len(lines)):
        lines[i] = elgamal_encrypt(lines[i]) + '\n'
    with open("law.txt", "w") as f:
        f.writelines(lines)