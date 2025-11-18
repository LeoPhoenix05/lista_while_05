#Q1. Imprimir números de 1 a 10
n = 1
while n <= 10:
    n += 1
    print(n)
###################################
###################################


#Q2. Contagem regressiva de 10 a 1
n = 10
while n >= 1:
    n -= 1
    print(n)
###################################
###################################
#Q3. Números pares de 0 a 20
n = 0
while n <= 20:
    n += 2
    print(n)
###################################
###################################
#Q4. Ímpares de 1 a 19
n = 1
while n <= 19:
    n += 2
    print(n)
###################################
###################################
#Q5. Contar de 1 até o número informado
fim = int(input("write a number: "))
n = 1
while n <= fim:
    n += 1
    print(n)
###################################
###################################
#Q6. Imprimir palavra 5 vezes
palavra = input("write a word: ")
n = 1
while n <= 5:
    n += 1
    print(palavra)
###################################
###################################
#Q7. Tabuada do 2
n = 1
while n <= 10:
    n += 1
    print(2, "x", n, "=", 2*n)
###################################
###################################
#Q8. Tabuada de qualquer número
num = int(input("Number: "))
n = 1
while n <= 10:
    n += 1
    print(num, "x", n, "=", num*n)
###################################
###################################
#Q9. Pedir 5 nomes e imprimir
n = 1
while n <= 5:
    nome = input("write a word: ")
    n += 1
    print(nome)
###################################
###################################
#Q10. Somar 5 números
n = 1
soma = 0
while n <= 5:
    num = int(input("write a number: "))
    soma += num
    n += 1

print("Soma =", soma)
###################################
###################################
#Q11. Múltiplos de 5 até 50
n = 0
while n <= 50:
    print(n)
    n += 5
###################################
###################################
#Q12. Números de 0 até o digitado
fim = int(input("write a number: "))
n = 0
while n <= fim:
    print(n)
    n += 1
#########################################################
#########################################################
#Q13. Pedir números até digitar 0
num = int(input("write a number (0 to stop): "))
while num != 0:
    num = int(input("write a number (0 to stop): "))
#########################################################
#########################################################
#Q14. Pedir senha até digitar 1234
senha = input("password: ")
while senha != "1234":
    senha = input("password: ")
print("Acess OK!")
#########################################################
#########################################################
#Q15. Números de 1 a 100 divisíveis por 10
n = 1
while n <= 100:
    if n % 10 == 0:
        print(n)
    n += 1
#########################################################
#########################################################
#Q16. Primeiros 20 números naturais
n = 1
while n <= 20:
    print(n)
    n += 1
#########################################################
#########################################################
#Q17. Mostrar letras de uma palavra
palavra = input("write a word: ")
i = 0
while i < len(palavra):
    print(palavra[i])
    i += 1
#########################################################
#########################################################
#Q18. Soma de 1 até o número digitado
fim = int(input("write a number: "))
n = 1
soma = 0
while n <= fim:
    soma += n
    n += 1
print("Soma =", soma)
#########################################################
#########################################################
#Q19. Pedir números até digitar negativo
num = int(input("write a number (negative to stop): "))
while num >= 0:
    num = int(input("write a number (negative to stop): "))
#########################################################
#########################################################
#Q20. Contar letras de uma palavra
palavra = input("Digite uma palavra: ")
i = 0
cont = 0
while i < len(palavra):
    cont += 1
    i += 1
print("Quantidade de letras:", cont)
#########################################################
#########################################################
#Q21. Números de 50 a 100
n = 50
while n <= 100:
    print(n)
    n += 1
#########################################################
#########################################################
#Q22. Sequência de 2 em 2 até 30
n = 0
while n <= 30:
    print(n)
    n += 2
#########################################################
#########################################################
#Q23. Pedir 10 números e mostrar só os pares
n = 1
while n <= 10:
    num = int(input("Number: "))
    if num % 2 == 0:
        print("Par:", num)
    n += 1
#########################################################
#########################################################
#Q24. 15 primeiros múltiplos de 3
n = 1
cont = 0
while cont < 15:
    print(n * 3)
    cont += 1
    n += 1
#########################################################
#########################################################
#Q25. Pedir notas até digitar -1 e mostrar quantas foram
nota = float(input("Not (-1 to stop): "))
cont = 0

while nota != -1:
    cont += 1
    nota = float(input("Not (-1 to stop): "))

print("Quantidade de notas digitadas:", cont)
#########################################################
#########################################################
#Q26. Fatorial
num = int(input("write a number: "))
res = 1
n = num
while n > 0:
    res *= n
    n -= 1
print("Fatorial =", res)
#########################################################
#########################################################
#Q27. Contar vogais em uma frase
frase = input("write a phrase: ")
i = 0
vogais = 0
while i < len(frase):
    if frase[i].lower() in "aeiou":
        vogais += 1
    i += 1
print("Vogais:", vogais)
#########################################################
#########################################################
#Q28. Pedir números até soma > 50
soma = 0
while soma <= 50:
    num = int(input("Number: "))
    soma += num
print("Soma final:", soma)
#########################################################
#########################################################
#Q29. Média de 5 idades
n = 1
soma = 0
while n <= 5:
    idade = int(input("write an age: "))
    soma += idade
    n += 1
print("Média =", soma / 5)
#########################################################
#########################################################
#Q30. Pedir números até digitar 'fim'
lista = []
num = input("write a number or  'end': ")

while num != "end":
    lista.append(num)
    num = input("write a number or  'end': ")

print(lista)
#########################################################
#########################################################