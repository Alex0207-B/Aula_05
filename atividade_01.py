
nota1 = float(input('Informe a primeira nota: '))
nota2 = float(input('Informe a segunda nota: '))
nota3 = float(input('Informe a terceira nota: '))
nota4 = float(input('Informe a quarta nota: '))

med = (nota1 + nota2 + nota3 + nota4) /4

if med >= 7:
    print('Aprovado')
elif med >= 5:
    print('Recuperação')
else:
    print('Reprovação')