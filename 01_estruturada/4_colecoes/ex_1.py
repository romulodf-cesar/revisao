# lista --> coleção de dados ordenada, mutável e heterogênea

lista_numeros = [1, 2, 3, 4, 5]
print(lista_numeros)

for numero in lista_numeros:
    print(numero)

# tupla --> coleção de dados ordenada, imutável e heterogênea

tupla_numeros = (1, 2, 3, 4, 5)
# tupla_numeros[0] = 10 # isso vai gerar um erro, pois tuplas são imutáveis
print(tupla_numeros)
for numero in tupla_numeros:
    print(numero)
# conjunto --> coleção de dados não ordenada, mutável e heterogênea
conjunto_numeros = {7, 6, 9, 3, 4, 5, 8, 1, 9, 6, 7, 10}
print(conjunto_numeros)
# dicionário --> coleção de dados não ordenada, mutável e heterogênea
dicionario_numeros = {'um': 1, 'dois': 2, 'três': 3, 'quatro': 4, 'cinco': 5}
print(dicionario_numeros)