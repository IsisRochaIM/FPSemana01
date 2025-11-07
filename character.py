nome1 = str(input())
ataque1 = int(input())
defesa1 = int(input())

nome2 = str(input())
ataque2 = int(input())
defesa2 = int(input())

nome3 = str(input())
ataque3 = int(input())
defesa3 = int(input())



valores1 = (ataque1, defesa1)
valores2 = (ataque2, defesa2)
valores3 = (ataque3, defesa3)

lista = [
    [nome1, valores1],
    [nome2, valores2],
    [nome3, valores3]
]

print(lista)

if(ataque1 > ataque2 and ataque1 > ataque3):
    print("Ataque " + str(nome1) + " " + str(ataque1))

elif(ataque2 > ataque1 and ataque2 > ataque3):
    print("Ataque " + str(nome2) + " " + str(ataque2))

elif(ataque3 > ataque2 and ataque3 > ataque1):
    print("Ataque " + str(nome3) + " " + str(ataque3))

elif(ataque1 == ataque2 and ataque1 > ataque3):
    print("Ataque " + str(nome1) + " " + str(ataque1))

elif(ataque1 == ataque3 and ataque1 > ataque2):
    print("Ataque " + str(nome1) + " " + str(ataque1))

elif(ataque2 == ataque3 and ataque2 > ataque1):
    print("Ataque " + str(nome2) + " " + str(ataque2))

elif(ataque1 == ataque2 and ataque1 == ataque3):
    print("Ataque " + str(nome1) + " " + str(ataque1))


if(defesa1 > defesa2 and defesa1 > defesa3):
    print("Defesa " + str(nome1) + " " + str(defesa1))

elif(defesa2 > defesa1 and defesa2 > defesa3):
    print("Defesa " + str(nome2) + " " + str(defesa2))

elif(defesa3 > defesa2 and defesa3 > defesa1):
    print("Defesa " + str(nome3) + " " + str(defesa3))

elif(defesa1 == defesa2 and defesa1 > defesa3):
    print("Defesa " + str(nome1) + " " + str(defesa1))

elif(defesa1 == defesa3 and defesa1 > defesa2):
    print("Defesa " + str(nome1) + " " + str(defesa1))

elif(defesa2 == defesa3 and defesa2 > defesa1):
    print("Defesa " + str(nome2) + " " + str(defesa2))

elif(defesa2 == defesa3 and defesa2 == defesa1):
    print("Defesa " + str(nome1) + " " + str(defesa1))