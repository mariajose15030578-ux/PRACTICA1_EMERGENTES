#Funciones
#funacionde parametros ni devolucion de valor 
def saludar():
    print("Hola, bienvenidos al curso de Python")
# Funcion con parametros
def saludo(nombre):
    print("Hola"+nombre+"bienvenido a clases")
    
#Funcion que devuelve valores
def suma(a, b):
    return a + b

#Establecer valroes por defecto para los parametros de una funcion
def bienvenida(nombre="Estudiante"):
    print("Bienvenido",nombre)
    
# Funcion con argumentos variables 
def sumador(*args):
    return sum(args)
    
# Llamada a la funcion
print(sumador(1,2,3,4,5))
print(sumador(4,5,6))
