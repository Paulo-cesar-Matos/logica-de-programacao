import time
cont = int(input("Escolha um valor para a contagem "))
cont2 = cont
inicio = 1
while inicio <= cont:
    print(f"{inicio}")
    inicio += 1
    time.sleep(1)
print("Foi tudo")
time.sleep(3)
while cont2 > 0:
    print(f"voltando {cont2}")
    cont2 -= 1
    time.sleep(1)
print("terminou tudo tudo")
time.sleep(1)