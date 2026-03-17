# Diccionario -> macen a pares de clave-valor
mi_diccionario = {'nombre':'Bruno Diaz','edad':25,'ciudad':'La Paz'}
print(mi_diccionario)

# Acceder a un valor
print(mi_diccionario['nombre'])
print(mi_diccionario['ciudad'])

# Agregar elementos
mi_diccionario[ 'profesion' ] = 'Ingeniero'
print(mi_diccionario)

# Eliminar un elemento
del mi_diccionario['ciudad']
print(mi_diccionario)

#obtener claves de diccionario
print(mi_diccionario.keys())

#obtener valores de diccionario
print(mi_diccionario.values())

#Verificar si una cable existe
if 'ciudad' in mi_diccionario:
    print("Clave encontrada")
    
#Recorrido de un diccionario
for clave, valor in mi_diccionario.items():
    print("[Clave: ]",clave, "[Valor: ]",valor)
