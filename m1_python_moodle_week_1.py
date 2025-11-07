print("--- INICIO DEL INGRESO DE DATOS DEL PRODUCTO ---")

#Primero haremos el bloque de validacion para el nombre del producto
# El bucle lo voy a repetir hasta que el usuario ingrese algo no vacío.
while True:
    nombre_producto = input("Ingrese el nombre del producto: ").strip()
    
    if len(nombre_producto) > 0:
        # Valor correcto, se rompe el bucle.
        break
    else:
        print("Error: El nombre del producto no puede estar vacío. Inténtelo de nuevo.")

# --- 3. Bloque de Validación para el PRECIO ---
# El bucle se repite hasta que sea un número positivo. break
while True:
        try:
            precio_unitario = float(input("Ingrese el precio: "))
            if precio_unitario <= 0:
                print("Ese valor no es correcto, ingrese un numero positivo")
                continue
            elif precio_unitario > 1:
                print("Numero valido:", precio_unitario)
                break
        except ValueError:
              print("Ese numero no es valido intenta de nuevo vez...")
#Ahora realizo el bloque de validacion para la cantidad
# El bucle se repite hasta que sea un número entero positivo.
while True:
        try:
            cantidad = int(input("Ingrese la cantidad a comprar (unidades): "))
            if cantidad <= 0:
                print("Cantidad invalida ingrese de nuevo la cantidad")
                continue
            elif cantidad > 1:
                print("Numero valido:", cantidad)
                break
        except ValueError:
             print("Ingrese una cantidad valida, solo numeros")
#Aqui realizo el cálculo y resultado final ---

#Realizo el cálculo una vez que todos los datos son válidos
costo_total = precio_unitario * cantidad 

print("--- RESUMEN DE LA COMPRA ---")
print(f"Producto: {nombre_producto}""|"f"Precio Unitario: ${precio_unitario}""|"f"Cantidad: {cantidad}""|"f"Costo Total: ${costo_total}")