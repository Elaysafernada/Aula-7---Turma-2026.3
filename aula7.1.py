#é possivel colocar uma lista, tupla ou qualquer outra variável composta dentro de uma lista pelo simbolo ([]), ára lista, () para tupla, etc

lista = [1,"bolo", [1,2,3]]
#para trabalhar com um item de uma variável composta dentro de uma lista, primeiro você tem que chamar a posição da variavel dentro da lista e então fazer a chamada da posição da variavel dentro da lista e então fazer a chamada da posição do item na variavel, neste exemplo:
#primeito chamamos a posição da lista [2] depois chamamos o item na posição 1 dentro dela [1]
print(lista[2][1])
#incluiu uma os itens da tupla dentro da lista
lista.extend((1,2,3))
print(lista)
#O .pop () neste caso vai tirar a tupla de dentro da lista e colocar cada item dela separadamente
lista.extend(lista.pop(2))
print(lista)