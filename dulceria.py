#leonardo vargas flores

usuario = "Pepe"
contra = "Tlacuache123"
usuario_bien = input("Ingrese su usuario: ")
contra_bien = input("Ingrese su contraseña: ")
if usuario.lower() == usuario_bien.lower()and contra.lower() == contra_bien.lower():
    print("Felicidades, por el rango")
    
    
print("menu")
nombre=input("nombre primer producto")
precio=input("precio del primer producto")
marca=input("marca del primer producto")
nombre=input("nombre del segundo producto")
precio=input("precio del segundo producto")
marca=input("marca del segundo producto")
nombre=input("nombre del tercer producto")
precio=input("precio del tercer producto")
marca=input("marca del tercer producto")

print("Venta")
producto1 = int(input("¿Cuántos compró? "))
precio = 20
resul = producto1 * precio
print("El precio del primer producto es:", resul)

producto2 = int(input("¿Cuántos compró? "))
precio = 20
resul = producto2 * precio
print("El precio del segundo producto es:", resul)

producto3 = int(input("¿Cuántos compró? "))
precio = 20
resul = producto3 * precio
print("El precio del tercer producto es:", resul)

print("factura")

nombre=input("nombre del cliente")
producto=input("producto")
direccion=input("direccion")
cantidad=float(input("ingrese cantidad"))
precio=float(input("precio"))
total=float(input("total"))

print(" FACTURA")
print("Cliente:", nombre)
print("Dirección:", direccion)
print("Producto:", producto)
print("Cantidad:", cantidad)
print("Precio unitario: $", precio)
print("Total a pagar: $", total)

if contra and usuario:
    print("usuario o contraseña incorrectos.")












