# Conversor de temperatura

def farenheit(temperatura):
    farent = (temperatura * 1.8) + 32
    return farent

def kelvin(temperatura):
    kelvin = temperatura + 237
    return kelvin
   

temperatura = float(input('Digite a temperatura em graus Celcius: '))
print(f' A conversão de celsius para farenheit é de {farenheit(temperatura)}')
print(f' A conversão de celsius para kelvin é de {kelvin(temperatura)}')