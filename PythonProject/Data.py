from Password import g_password

def add_data():
    file_username = open("username.txt", "w")
    file_password = open("password.txt", "w")
    file_law = open("law.txt", "w")

    for i in range(7):
        name = input(f"Введіть ім'я користувача {i + 2}: ")
        file_username.write(str(name) + '\n')

        password = g_password()
        file_password.write(str(password) + '\n')
        print('Ваш пароль: ', password)

        l = input("Введіть права користувача ['E, R, W, A', 'K, E', 'K, A, E', 'R, E']: ")
        file_law.write(str(l) + '\n')
        print('Ваші права:', l)

def edit_data():
    line_number = int(input('Введіть номер користувача який треба замінити: ')) - 1

    new_text = str(input('Введіть новий логін користувача: '))
    with open("username.txt", "r") as f:
        lines = f.readlines()
    lines[line_number] = new_text + '\n'
    with open("username.txt", "w") as f:
        f.writelines(lines)

    new_parol = str(g_password())
    print("Пароль: ", new_parol)
    with open("password.txt", "r") as f:
        lines = f.readlines()
    lines[line_number] = new_parol + '\n'
    with open("password.txt", "w") as f:
        f.writelines(lines)
    l = input("Введіть права користувача ['E, R, W, A', 'K, E', 'K, A, E', 'R, E']: ")
    with open("law.txt", "r") as f:
        lines = f.readlines()
    lines[line_number] = l + '\n'
    with open("law.txt", "w") as f:
        f.writelines(lines)

def del_data():
    line_number = int(input('Введіть номер користувача для видалення: ')) - 1
    with open("username.txt", "r") as f:
        lines = f.readlines()
    if 0 <= line_number < len(lines):
        lines.pop(line_number)
    with open("username.txt", "w") as f:
        f.writelines(lines)

    with open("password.txt", "r") as f:
        lines = f.readlines()
    if 0 <= line_number < len(lines):
        lines.pop(line_number)
    with open("password.txt", "w") as f:
        f.writelines(lines)

def idint():
    i = 0
    while i != 3:
        n = input('Введіть логін: ')
        p = input('Введіть пароль: ')
        with open("username.txt") as f1:
            users = [line.strip() for line in f1]
        if n not in users:
            print(f'Помилка логіну. У вас є ще {3 - i - 1} спроби.')
            i += 1
        else:
            with open("password.txt") as f2:
                passwords = [line.strip() for line in f2]
                if p in passwords:
                    i = users.index(n)
                    print("Ідентифікація пройшла успішно!")
                    with open("law.txt") as f1:
                        law = [line.strip() for line in f1]
                    print('До каталогу файлів A, B, C, D, E ви можете застосовувати: ', law[i])
                    return