# languages = ['Spanish', 'English', 'Russian', 'Chinese']
# index = 0

# for language in languages:
#     print(f' Index {index} and language {language}')
#     index += 1

# languages = ['Spanish', 'English', 'Russian', 'Chinese']

# list(enumerate(languages))

# for index, language in enumerate(languages, 1):
#     print(f'Index {index} and language {language}')

developers = ['Naomi', 'Dario', 'Jessica', 'Tom']
ids = [1, 2, 3, 4]

list(zip(developers, ids))

for name, id in zip(developers, ids):
    print(f'Name: {name}')
    print(f'ID: {id}')