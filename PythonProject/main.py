from Data import add_data, edit_data, del_data, idint
from  Ask import ask
from EGamal import elgamal

file_username = open("username.txt", "w")
file_password = open("password.txt", "w")
file_username.write(str('Admin') + '\n')
file_password.write(str('pfjwbnoHH') + '\n')
file_username.close()
file_password.close()
i = 0
while i != 3:
    n = input('Введіть логін: ')
    p = input('Введіть пароль: ')
    with open("username.txt") as f1:
        users = [line.strip() for line in f1]
    if n not in users:
        print(f'Помилка логіну. У вас є ще {3-i-1} спроби.')
        i += 1
    else:
        with open("password.txt") as f2:
            passwords = [line.strip() for line in f2]
            if p in passwords:
                i = users.index(n)
                print("Ідентифікація пройшла успішно!")
                add_data()
                i = ask(i)
                if i == 3:
                    break
                while True:
                    d = input('Для редагування введіть "r", для видалення "del", увійти як інший користувач "-": ')
                    if d == 'r':
                        i = ask(i)
                        if i == 3:
                            break
                        else:
                            edit_data()
                    elif d == 'del':
                        i = ask(i)
                        if i == 3:
                            break
                        else:
                            del_data()
                    elif d == '-':
                        i = ask(i)
                        if i == 3:
                            break
                        else:
                            f = True
                            while f == True:
                                i = idint()
                                f = input("Увійти як інший користувач '+', завершити роботу '-':")
                                if f == '-':
                                    elgamal()
                                    f = False
                    else:
                        continue
            else:
                print(f'Помилка. У вас є ще {3 - i - 1} спроби!')
                i += 1