import math
e = 2.7182818285
y = float(input("Qual a média de gols do time que você quer calcular a probabilidade? "))
prob = []
for k in range (5):
    calc = ((y **k) * (e**-y)) / math.factorial(k)
    prob.append(calc)
print("As chances do time fazer")
porcentagens = []
for i in range (5):
    print(f"{i} gols são {round(prob[i]*100,2)}%")
    montante_1 = round(prob[i]*100,2)
    porcentagens.append(montante_1)
montante_2 = 0
for i in range (5):
    montante_2 += porcentagens[i]
resto = 100-montante_2
print("")
print("As chances do time fazer 5 ou mais gols são: ")
print(f"{round(resto,2)}%")
