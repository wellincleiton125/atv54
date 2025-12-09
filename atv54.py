numeros = []
soma_par = 0
soma_impar = 0
for i in range(10):
    numero = int(input("Digite um número: "))
    numeros.append(numero)
    if numero % 2 ==0:
        soma_par += numero
    else:
        soma_impar += numero
print(f"{numeros} pares: {soma_par}, ímpares: {soma_impar}")    