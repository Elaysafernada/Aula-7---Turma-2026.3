set = {1,2,3}
print(set)

#.add(elemento) simplesmente adiciona o elemento ao set caso ele não exista
set.add(4)
print(set)

#como o valor "1" já existe dentro do set o .add() não adicionará novamente
#Simplesmente não fará nada e o código continua
set.add(1)
print(set)

tupla = (9,10,11)
lista = [12,13,14]

#.update([valor, valor]) adicionará todos os valores de uma vez ao set
set.update([5,6,7])
print(set)

#Listas não podem ser adicionadas como uma lista, somente seus valores 
#já tuplas podem ser adicionadas como tupla intera no set
set.update([8,tupla],lista)
print(set)

#.remove(elemento) remove o elemento do set
set.remove(2)
print(set)

#caso o elemento não exista no set, ocorrerá erro
#set.remove(20)
#print(set)

#.discard(elemento) também remove o elemento especificado no set
set.discard(3)
print(set)

#caso o elemento não exista no set ele não gera a mensagem de erro e simplesmente continua o código
set.discard(30)
print(set)
