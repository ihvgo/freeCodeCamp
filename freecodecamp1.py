# salario = input('Digite seu salário: R$ ')
# salario_int = int(salario)

# horas_trabalhadas = input('Quantas horas você trabalha por mês? ')
# horas_trabalhadas_int = int(horas_trabalhadas)

# salario_hora = salario_int / horas_trabalhadas_int

# print(f'Seu salário por hora é de: R${salario_hora:.2f}')

# nome = input('Digite seu nome: ')

# print(f'Olá {nome}, seja bem-vindo.')

# num1 = int(input('Digite um número: '))
# num2 = int(input('Digite outro número: '))

# if num1 > num2:
#     print(f'O número {num1} é maior.')
# elif num1 < num2:
#     print(f'O número {num2} é maior.')
# else:
#     print('Os dois números são iguais.')

# def say_hello():
#     name = input('What is your name? ')
#     return 'Hello ' + name

# def uppercase_decorator(func):
#     def wrapper():
#         original_func = func()
#         modified_func = original_func.upper()
#         return modified_func
#     return wrapper

# say_hello_res = uppercase_decorator(say_hello)

# print(say_hello_res())

# def greet():
#     pass
    
# print(greet()) # ?

import random

numero_secreto = random.randint(1, 10)
palpite = 0
tentativas = 5

while palpite != numero_secreto:
    palpite = int(input('Adivinhe o número você tem 5 tentativas (1-10): '))
    if palpite != numero_secreto:
        tentativas -= 1
        print(f'Errou! Tenta de novo. Você tem mais {tentativas} tentativas.')
        if tentativas == 0:
            print(f'Você não tem mais tentivas. O número era {numero_secreto}.')
print('Acertou. Parabéns!')

# words = ['sky', 'apple', 'rhythm', 'fly', 'orange']

# for word in words:
#     for letter in word:
#         if letter.lower() in 'aeiou':
#             print(f"'{word}' contains the vowel '{letter}'")
#             break
#     else:
#         print(f"'{word}' has no vowels")