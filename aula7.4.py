#O que diferencia o set do dicionário é o tratamento de seus valores, se o valor vier como (<chave/key>: <valor>) a variavel é um dicionário
#caso contrário é um set
dicionario = {"nome": "patrick", "idade": 20}

#.keys() retorna somente as chaves/keys do dicionario
print(dicionario.keys())

#.values() retorna somente os valores do dicionario
print(dicionario.values())

#.items() retorna ambos chave/key e valor como pares
print(dicionario.items())