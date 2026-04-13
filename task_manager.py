import json
import os
from datetime import date

FILE = 'tasks.json'
tasks = {}
priorities = {1: 'Низкий', 2: 'Средний', 3: 'Высокий'}


def load_tasks(file):
    global tasks
    if not os.path.exists(file):
        with open(file, 'w') as inf:
            json.dump(tasks, inf)
    with open(file, mode='r') as inf:
        if os.path.getsize(file):
            tasks = json.load(inf)


def save_tasks(file):
    global tasks
    with open(file, mode='w') as ouf:
        json.dump(tasks, ouf)


def show_tasks():
    if tasks.keys():
        tasks_list = []
        print('\t------------------------------------------------------')
        print(format('\t|Задача', '<25'), format('Дедлайн', '<10'), '\t\tПриоритет|')
        for i, elem in enumerate(tasks.keys()):
            term = tasks[elem]
            print('\t|' + format(f'{i + 1}. {elem.capitalize()}', '<23'),
                  format(f'{term[0]} \t\t{priorities[term[1]]}', '<22') + '|')
            tasks_list.append((i + 1, elem))
        print('\t------------------------------------------------------')
        return tasks_list
    else:
        print('Пока что задач нет')


def add_task():
    task = input('\tВведите название задачи: ').capitalize()
    while True:
        deadline = input('\tВведите дедлайн задачи в формате DD.MM.YYYY: ')
        try:
            term = list(map(int, deadline.split('.')))
            deadline = date(year=term[2], month=term[1], day=term[0])
            if deadline < date.today():
                print('\tДедлайн не может быть раньше, чем сегодня!')
                continue
            break
        except Exception as e:
            print('\tОшибка формата ввода!')
    while True:
        priority = input('\tВведите приоритет задачи цифрой от 1 до 3, где 3 - наиболее важная, 1 - менее важная: ')
        try:
            priority = int(priority)
            if not (0 < priority < 4):
                print('\tПриоритет задачи должен быть от 1 до 3!')
                continue
            break
        except Exception as e:
            print('\tОшибка формата ввода!')
    tasks[task] = (deadline.strftime('%d.%m.%Y'), priority)
    print(f'Задача {task} добавлена')


def delete_task():
    while True:
        try:
            tasks_list = show_tasks()
            task_id = int(input('\tВведите номер задачи, которую хотите удалить: '))
            task = list(filter(lambda x: x[0] == task_id, tasks_list))
            del tasks[task[0][1]]
            break
        except Exception as e:
            print('\tОшибка формата ввода')
    print(f'\tЗадача {task[0][1]} удалена')


def menu():
    flag = True
    while flag:
        while True:
            save_tasks(FILE)
            print('\nМеню:\n1 - добавить задачу;\n2 - отметить выполненной;\n3 - показать список;\n4 - выход.')
            command = input('Введите номер команды (только число): ')
            print()
            match command:
                case '1':
                    add_task()
                case '2':
                    delete_task()
                case '3':
                    show_tasks()
                case '4':
                    flag = False
                    break


load_tasks(FILE)
print('Добро пожаловать в Task Manager!\n')
menu()
