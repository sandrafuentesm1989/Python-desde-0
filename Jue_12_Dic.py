#Pedir nombre y edad, imprimir una frase con esos datos.
nombre=input('Escriba su nombre aquí:')
print(f'Hola {nombre}!')


#Calcular IMC (peso/altura²).
peso=int(input('Ingrese su peso en kg:'))
altura=float(input('Ingrese su altura en m:'))

IMC=peso/(altura**2)
print(f'Su IMC es de {IMC}')

#Sumar, restar, multiplicar y dividir dos números pedidos con input().
numero1=int(input('Ingrese un número:'))
numero2=int(input('Ingrese otro número:'))
resultado_suma=numero1+numero2
resultado_resta=numero1-numero2
resultado_mult=numero1*numero2
resultado_divis=numero1/numero2

print(f'El resultado de la suma es: {resultado_suma}, de la resta es: {resultado_resta}, de la multiplicación: {resultado_mult}, y de la división: {resultado_divis}')


#Convertir temperatura C → F.
celsius=int(input('Ingrese los grados en C°:'))
celsius_a_farenheit=celsius*(9/5)+32

print(f'{celsius}° grados Celsius equivalen a {celsius_a_farenheit}° Farenheit')

#Dado un número, mostrar su triple.

numero=int(input('Ingrese un número:'))
triple_numero=numero*3
print(f'El triple de {numero} es {triple_numero}')


