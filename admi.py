#leonardo vargas flores
admin_usuario = "admin"
admin_contraseña = "1234"

usuario_ingresado = input("Ingrese su usuario: ")
contraseña_ingresada = input("Ingrese su contraseña: ")

if usuario_ingresado == admin_usuario and contraseña_ingresada == admin_contraseña:
    print("\nAcceso concedido ")
    print(" MENÚ DE ADMINISTRADOR ")
    print("1. Agregar nuevo usuario")
    print("2. Modificar contraseña")
    print("3. Agregar productos")

    opcion = input("Seleccione una opción (1, 2 o 3): ")

    if opcion == "1":
        nuevo_usuario = input("Ingrese el nuevo usuario: ")
        nueva_contraseña = input("Ingrese la contraseña del nuevo usuario: ")
        print("Usuario agregado correctamente:", nuevo_usuario)

    elif opcion == "2":
        usuario_modificar = input("Ingrese el usuario para cambiar su contraseña: ")
        nueva_contraseña = input("Ingrese la nueva contraseña: ")
        print("Contraseña modificada correctamente para:", usuario_modificar)

    elif opcion == "3":
        producto = input("Ingrese el nombre del producto: ")
        precio = float(input("Ingrese el precio del producto: "))
        print("Producto agregado correctamente:", producto, "- Precio: ", precio)

    else:
        print("Opción no válida")

else:
    print("\n Vuelva a intentar")


