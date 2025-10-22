people = {'Иван': 'Ленина 10', 'Мария': 'Победы 25', 'Олег': 'Советская 5'}  # наш словарь
choice = 0  # переменная для выбора

print('Адреса:', people)

while choice != 4:
    print("\nЧто вы хотите сделать?")
    print("1 - Показать всех людей и их адреса")
    print("2 - Изменить адрес человека")
    print("3 - Удалить человека из списка")
    print("4 - Выйти из программы")
    choice = input("Введите номер действия: ")

    if choice == 1:
        name = input('Кого удалить? ')
        if name in people:
            del people[name]
        else:
            print('Нет такого человека')

    if choice == 2:
        name = input('Кому изменить адрес? ')
        new_address = input('Новый адрес: ')
        if name in people:
            people[name] = new_address
        else:
            print('Нет такого человека')

    if choice == 3:
        print('Адреса:', people)