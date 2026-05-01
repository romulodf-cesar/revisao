# crie um algoritmo que leia um numero
# e mostre se ele e par ou impar.

# leia um númeiro inteiro que representa
# ler um número inteiro
numero = int(input('Digite o número do box'))
# exception para verificar se o tipo é inteiro se não for inteiro 
match numero:
        case 120:
            print('Loja da Verônica')
        case 121:
            print('Loja do João')
        case 122:
            print('Loja do Maria')
        case _:
            print('Boxe não encontrado')

