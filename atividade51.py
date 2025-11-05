# Leia um inteiro e informe:
# se é par ou ímpar;
# se é positivo, negativo ou zero;
# se é múltiplo de 5.
# Ex.: -10 → “Par, Negativo, Múltiplo de 5”.
n= int(input(f"digite um número:"))
if n % 2 == 0:
    poi= "par"
else:
    poi = "Ímpar"

if n > 0:
    pon= "positivo"
else:
    pon= "negativo"

if n % 5 == 0:
    mon= "Múltiplo de 5"
else:
    mon= "Não múltiplo de 5"

print (f"o número {n} é: {poi},{pon},{mon}. ")