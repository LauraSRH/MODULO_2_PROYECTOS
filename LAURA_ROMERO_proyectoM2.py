# Modulo 2, actividad 1, largo de una palabra.
# Mostrar el mensaje con el largo de la palabra ingresada.
mensaje = "Ingrese una palabra de 4 a 8 letras: "
palabra = input(mensaje).strip()  # Elimina espacios al inicio/final

#Muestra el numero de carácteres de la palabra ingresada, y valida que tenga entre 4 y 8 letras.
# Muestra que sean letras y no digitos.
while True:
     # Validar que solo contenga letras
    if not palabra.isalpha():
        print("Error: Solo se permiten letras (sin números ni caracteres especiales).")
        palabra = input(mensaje).strip()
        continue
    if len(palabra) < 4: #aqui valida que tenga minimo 4 letras con el len de la palabra
        print("Hacen falta letras, tiene", len(palabra), "letras")
        palabra = input(mensaje)
    elif len(palabra) > 8: #aqui valida que tenga maximo 8 letras con el len de la palabra
        print("Sobran letras, tiene", len(palabra), "letras" )        
        palabra = input(mensaje)
    else: #si la palabra tiene entre 4 y 8 letras, muestra que es correcta
        print(palabra, "Es correcta.")
        break

# Verificación de la palabra con while
verificacion = input("Ingrese su palabra nuevamente: ")
while verificacion != palabra:
    print("Palabra incorrecta, intente de nuevo.")
    verificacion = input("Ingrese su palabra nuevamente: ")

print("Palabra correcta.")
print("Fin del programa.")


#############################################################################

#Actividad 2: Coordenadas en cuadrantes I, II, III, IV

# Solictar el ingreso de dos números enteros para X y Y como coordenadas
mensaje1 = "Ingrese un número entero para X: "
mensaje2 = "Ingrese un número entero para Y: "

# Validar y obtener coordenadas
while True:
    try:
        x = int(input(mensaje1))
        y = int(input(mensaje2))
        
        # Verificar que ninguna coordenada sea 0
        if x == 0 or y == 0:
            print("Error: Ninguna coordenada puede ser 0.")
            continue
        
        break  # Salir del bucle si todo es válido
    
    except ValueError:
        print("Error: Ingrese solo números enteros.")

# Determinar en qué cuadrante se encuentran las coordenadas (X,Y)
if x > 0 and y > 0:
    print(f"Las coordenadas ({x},{y}) se encuentran en el cuadrante I.")
elif x < 0 and y > 0:
    print(f"Las coordenadas ({x},{y}) se encuentran en el cuadrante II.")
elif x < 0 and y < 0:
    print(f"Las coordenadas ({x},{y}) se encuentran en el cuadrante III.")
elif x > 0 and y < 0:
    print(f"Las coordenadas ({x},{y}) se encuentran en el cuadrante IV.")
else:
    print(f"Las coordenadas ({x},{y}) se encuentran en el origen o en un eje.")
input("Presiona ENTER para salir...")