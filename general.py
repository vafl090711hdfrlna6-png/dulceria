

#lEONARDO VARGAS fLORES
admin_user = "admin"
admin_pass = "adminn123456"
usuario_user = "cliente"
usuario_pass = "cliente123"


nombre1 = nombre2 = nombre3 = ""
precio1 = precio2 = precio3 = 0.0
marca1 = marca2 = marca3 = ""


print("Bienvenido al sistema")
print("¿Cómo desea ingresar?")
print("1. Administrador")
print("2. Usuario")

opcion_ingreso = input("Seleccione (1 o 2): ")


if opcion_ingreso == "1":
    user = input("Ingrese usuario: ")
    password = input("Ingrese contraseña: ")

    if user.lower() == admin_user and password == admin_pass:
        print("\nAcceso como ADMINISTRADOR concedido ")
        print("1. Agregar nuevo usuario")
        print("2. Modificar contraseña")
        print("3. Agregar producto")

        opcion_admin = input("Seleccione una opción (1-3): ")

        if opcion_admin == "1":
            nuevo_usuario = input("Ingrese nuevo nombre de usuario: ")
            nueva_contra = input("Ingrese contraseña para el nuevo usuario: ")
            print("Usuario agregado:", nuevo_usuario)

        elif opcion_admin == "2":
            usuario_mod = input("Ingrese el usuario a modificar: ")
            nueva_pass = input("Ingrese nueva contraseña: ")
            print("Contraseña modificada para:", usuario_mod)

        elif opcion_admin == "3":
            prod = input("Ingrese el nombre del producto: ")
            precio = float(input("Ingrese el precio: "))
            print("Producto agregado correctamente:", prod, "- Precio: $", precio)

        else:
            print("Opción no válida.")

    else:
        print("Usuario o contraseña incorrectos. Vuelva a intentar.")


elif opcion_ingreso == "2":
    user = input("Ingrese usuario: ")
    password = input("Ingrese contraseña: ")

    if user.lower() == usuario_user and password == usuario_pass:
        print("\nAcceso como USUARIO concedido ")

        print("\n=== MENÚ DE USUARIO ===")
        print("1. Agregar productos")
        print("2. Venta")
        print("3. Factura")
        print("4. Salir")

        opcion_usuario = input("Seleccione una opción (1-4): ")

        # Agregar productos
        if opcion_usuario == "1":
            print("\nAGREGAR PRODUCTOS")
            nombre1 = input("Producto 1 - Nombre: ")
            precio1 = float(input("Producto 1 - Precio: "))
            marca1 = input("Producto 1 - Marca: ")

            nombre2 = input("Producto 2 - Nombre: ")
            precio2 = float(input("Producto 2 - Precio: "))
            marca2 = input("Producto 2 - Marca: ")

            nombre3 = input("Producto 3 - Nombre: ")
            precio3 = float(input("Producto 3 - Precio: "))
            marca3 = input("Producto 3 - Marca: ")

            print("\nProductos agregados con éxito.")

        # Venta de productos
        elif opcion_usuario == "2":
            if nombre1 == "" or nombre2 == "" or nombre3 == "":
                print("\nPrimero debe agregar productos antes de realizar una venta.")
            else:
                print("\nVENTA DE PRODUCTOS")
                print("1.", nombre1, "-", precio1)
                print("2.", nombre2, "-", precio2)
                print("3.", nombre3, "-", precio3)

                opcion_venta = input("Seleccione producto a comprar (1-3): ")

                if opcion_venta == "1":
                    cantidad = int(input("Ingrese cantidad: "))
                    total = precio1 * cantidad
                    print("Total a pagar por", nombre1, ":", total)

                elif opcion_venta == "2":
                    cantidad = int(input("Ingrese cantidad: "))
                    total = precio2 * cantidad
                    print("Total a pagar por", nombre2, ":", total)

                elif opcion_venta == "3":
                    cantidad = int(input("Ingrese cantidad: "))
                    total = precio3 * cantidad
                    print("Total a pagar por", nombre3, ":", total)

                else:
                    print("Opción de producto no válida.")

       
        elif opcion_usuario == "3":
            print("\nFACTURA")
            nombre_cliente = input("Nombre del cliente: ")
            rfc = input("RFC del cliente: ")
            direccion = input("Dirección del cliente: ")

            print("\n=== FACTURA ===")
            print("Cliente:", nombre_cliente)
            print("RFC:", rfc)
            print("Dirección:", direccion)
            print("Gracias por su compra.")

    
        elif opcion_usuario == "4":
            print("Saliendo del programa...")

        else:
            print("Opción no válida.")

    else:
        print("Usuario o contraseña incorrectos. Vuelva a intentar.")


else:
    print("Opción inválida. Reinicie el programa.")