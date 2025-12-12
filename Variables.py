# ----- VARIABLES -----
#Formas de escribir una variable

variable="Esta es mi variable."
print(variable)          #Asi muestro mi variable (A través de un print)
#Esta es mi variable

int_variable=5              #Variable tipo Int
print(int_variable)

bool_variable=False         #Variable Booleana
print(bool_variable)

print(variable,int_variable,bool_variable)   #Aqui muestro todas la variables en un solo mensaje






# --- CONVERSION DE VARIABLES ---
#Se pueden convertir variables de 2 maneras: 
#Implicita: Lo hace Python
#Explicita: Lo realiza el usuario manualmente

#VAriables que pueden convertirse:
#Int, Float, String, List, Tuple, Set

#Convertir un float en un entero

a=7.3
b=int(a)
print(f'Convertir un float {a} en un en un int {b}')

#De lista a tupla

c=[1,2,3,4,5]
d=tuple(c)

print(f' de list : {c} , a una tupla : {d}')

#De Tupla a lis

e=(1,2,3,4,5)
f=list(e)

print(f' de tuple : {e} , a una list : {f}')

#De list a set
g=[1,2,2,3,3,3,4,4,4,4,5,5,5,5,5]
h=set(g)

print(f' de list : {g} , a un set : {h}')