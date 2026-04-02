from random import choice, randint
import json
import os

FILE = 'data.json'
alpha = 'QWERTYUIOPASDFGHJKLZXCVBNM'
alpha += alpha.lower()
nums = '0123456789'
special = '*#$&'
chars = alpha + nums + special
passwords = {}


def random_char():
    type_of_char = randint(1, 7)
    if type_of_char in [1, 2, 3]:
        return choice(alpha)
    elif type_of_char in [4, 5]:
        return choice(nums)
    else:
        return choice(special)


def generate_password():
    len_password = randint(12, 15)
    result = ''
    for i in range(len_password):
        term = random_char()
        result += term
    return result


def load_passwords(file):
    global passwords
    if not os.path.exists(file):
        with open(file, 'w') as inf:
            json.dump(passwords, inf)
    with open(file, mode='r') as inf:
        if os.path.getsize(file):
            passwords = json.load(inf)


def save_passwords(file):
    global passwords
    with open(file, mode='w') as ouf:
        json.dump(passwords, ouf)


def write_services():
    if passwords.keys():
        services = []
        print('\tСписок сервисов, пароли которых сохранены:')
        for i, elem in enumerate(passwords.keys()):
            print(f'\t{i + 1}. {elem.capitalize()}')
            services.append((i + 1, elem))
        return services


def show_password():
    services = write_services()
    if not services:
        print('\tУ вас пока нет сохраненных паролей')
        return
    while True:
        try:
            id = int(input('\tВведите номер сервиса, пароль которого хотите узнать: '))
            break
        except ValueError:
            print('\tОшибка ввода! Попробуйте еще раз')

    term = list(filter(lambda x: x[0] == id, services))
    print(f'\tПароль для сервиса {term[0][1].capitalize()}: {passwords[term[0][1]]}')


def new_password():
    service = input('\tВведите название сервиса, для которого нужно сгенерировать пароль: ')
    if service.lower() in passwords.keys():
        ans = input('\tДанный сервис уже есть в базе. Вы хотите сгенерировать новый пароль? (y/n): ')
        if ans.strip() != 'y':
            return
    password = generate_password()
    passwords[service] = password
    save_passwords(FILE)
    print(f'\tСгенерированный пароль: {password}')


def menu():
    flag = True
    while flag:
        while True:
            print('\nМеню:\n1 - посмотреть существующий пароль;\n2 - сгенерировать новый пароль;\n3 - выход.')
            command = input('Введите номер команды (только число): ')
            print()
            match command:
                case '1':
                    show_password()
                case '2':
                    new_password()
                case '3':
                    flag = False
                    break


load_passwords(FILE)
print('Добро пожаловать в домашнее хранилище паролей!\n')
menu()
