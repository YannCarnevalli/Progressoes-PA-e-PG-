import math

#Definindo funções
def PA(a1, n, r):
    An = a1 + (n-1)*r
    return An

def PG(a1, n, q):
    An = a1 * q **(n-1)
    return An

def conta(an, a1, n, razao, tipo):
    if tipo == 1:
        print(f"Montando a conta, fica: {an} = {a1} + ({n} - 1) * {razao} ")
    else: 
        print(f"Montando a conta, fica: {an} = {a1} * {razao} ^ ({n}-1)")

#PA ou PG
while True:
    try:
        tipo = int(input("Gostaria de resolver PA ou PG? (Digite 1 ou 2): "))
        if tipo in (1, 2):
            break
        else:
            print("Erro! Digite apenas 1(PA) ou 2(PG)")
    except ValueError:
        print("Digite apenas números (1 ou 2)")

print("\nO que você precisa encontrar na conta??")
print("1. Para descobrir o termo que quer, digite '1'")
print("2. Caso queira descobrir o primeiro termo, digite '2' ")
print("3. Já Para descobrir o numero do termo, digite '3'")
print("4. Ou para descobrir a razão, digite '4'")

while True:
    try:
        achar = int(input('??: '))
        if achar in (1, 2, 3, 4):
            break
        else:
            print("Erro! Digite apenas números de 1 a 4")
    except ValueError:
        print("Digite apenas números!")
    

# Progressão Aritmética
if tipo == 1:
    print("\nProgressão aritmética: ")
    if achar == 1:
        a1 = float(input("Digite o primeiro termo: "))
        n = int(input("Digite o numero do termo que quer descobrir: "))
        r = float(input("Digite a razão: "))
        an = PA(a1, n, r)
        print(f"O {n} termo é: {an}")
        conta(an, a1, n, r, tipo)

    elif achar == 2:
        an = float(input("Digite o ultimo termo: "))
        n = int(input("Digite o numero do termo que você tem: "))
        r = float(input("Digite a razão: "))
        a1 = an - (n-1)*r
        print(f"O primeiro termo é: {a1}")
        conta(an, a1, n, r, tipo)
    
    elif achar == 3:
        a1 = float(input("Digite o primeiro termo: "))
        an = float(input("Digite o ultimo termo: "))
        r = float(input("Digite a razão: "))
        n = round(((an-a1) /r) + 1)
        print(f"Você tem : {n} termos")
        conta(an, a1, n, r, tipo)

    elif achar == 4:
        a1 = float(input("Digite o primeiro termo: "))
        an = float(input("Digite o ultimo termo: "))
        n = int(input("Digite o numero do termo que você tem: "))
        r = (an-a1) / (n-1)
        print(f"A razão é: {r}")
        conta(an, a1, n, r, tipo)

    else:
        print("Número invalido!")

#Progressão geométrica
elif tipo == 2:
    print("\nProgressão geométrica: ")
    if achar == 1:
        a1 = float(input("Digite o primeiro termo: "))
        n = int(input("Digite o numero do termo que quer descobrir: "))
        q = float(input("Digite a razão: "))
        an = PG(a1, n, q)
        print(f"O {n} termo é: {an}")
        conta(an, a1, n, q, tipo)

    elif achar == 2:
        an = float(input("Digite o ultimo termo: "))
        n = int(input("Digite o numero do termo que você tem: "))
        q = float(input("Digite a razão: "))
        a1 = an / (q ** (n - 1))
        print(f"O primeiro termo é: {a1}")
        conta(an, a1, n, q, tipo)
    
    elif achar == 3:
        a1 = float(input("Digite o primeiro termo: "))
        an = float(input("Digite o ultimo termo: "))
        q = float(input("Digite a razão: "))
        n = round((math.log(an / a1) / math.log(q)) + 1)
        print(f"Você tem aproximadamente: {n} termos")
        conta(an, a1, n, q, tipo)

    elif achar == 4:
        a1 = float(input("Digite o primeiro termo: "))
        an = float(input("Digite o ultimo termo: "))
        n = int(input("Digite o numero do termo que você tem: "))
        q = (an / a1) ** (1 / (n - 1))
        print(f"A razão é: {q}")
        conta(an, a1, n, q, tipo)