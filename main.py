my_dict = {}

key_name = input('Пожалуйста введите название ключа: ')
meaning_key = input('Пожалуйста введите значение ключа: ')
my_dict.update({key_name: meaning_key})

key_name_two = input('Пожалуйста введите название ключа: ')
meaning_key_two = input('Пожалуйста введите значение ключа: ')
my_dict[key_name_two] = meaning_key_two

key_name = input('Пожалуйста введите название ключа: ')
meaning_key = input('Пожалуйста введите значение ключа: ')
my_dict |= {key_name: meaning_key}

my_friends = 'Dania'
my_name = 'Nikita'
my_dict.setdefault('my_friends', my_friends)
my_dict.setdefault('my_name', my_name)

print(my_dict)
