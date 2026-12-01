lista = ["SENAC", 15, 5.55, 20-12]

#.append(item) adicionará o item ao FINAL da lista
lista.append("final")
print(lista)

#.insert(posição, item) adicionará o item na POSIÇÃO INDICADA
lista.insert(3,"25")
print(lista)

#.extend(lista) adiciona todos os itens da nova lista ao FINAL da lista original
lista2 = ["Novo começo", "meio", "fim"]

lista.extend(lista2)
print(lista)

frutas =["maça", "laranja", 1, 2]
#.remove(<valor>) remove SOMENTE a PRIMERA INSTANCIA do valor da lista
frutas.remove("laranja")
print(frutas)

#.pop(<posição>) remove o item na POSIÇÃO INDICADA e retorna o valor para reaproveitamento
frutas.pop(1)
print(frutas)

#del lista[<posição>] remove o item na posição indicada e NÃO RETORNA nenhum valor
del frutas [0]
print(frutas)

#.clear() exclui todos os itens da lista retornando ela vazia
frutas.clear()
print(frutas)