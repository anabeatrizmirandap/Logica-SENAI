#Operadores Relacionais

#maior >
#menor <
#Igual ==
#Diferente !=

num1 = 5
num2 = 7
print(num1 > num2)
print(num1 < num2)
print(num1 == num2)
print(num1 != num2)


#Soclicitar uma temperatura
temperatura = float(input('Digite uma temperatura:'))

temperatura_amena = 25

#Verificar se a temperatura é maior que a amena
if temperatura > temperatura_amena:
    print('Ta calor')
elif temperatura == temperatura_amena :
    print('Ta ameno')
else:
    print('Ta frio')
    
    