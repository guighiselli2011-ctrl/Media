nota1 = int(input("Digite sua nota de matemática: "))
nota2= int(input("Digite sua nota de Portugues: "))
nota3= int(input("Digite sua nota de Historia: "))

media=(nota1 + nota2 + nota3)/3
if media >=7:
    print("Aprovado")

elif media >=5:
    print("Recuperação")

else:
    print("Reprovado")

    falta= 5 - media
    print(falta)