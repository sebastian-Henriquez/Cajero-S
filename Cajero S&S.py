from datetime import datetime

def menu_cajero():

    print("=" * 35)
    print("         CAJERO S&S")
    print("=" * 35)

    cantidad = int(input("¿Cuántos usuarios desea registrar?: "))

    usuarios = {}

    for i in range(cantidad):

        print(f"\nREGISTRO USUARIO {i+1}")

        identificacion = input("Identificación: ")
        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        cuenta = input("Número de cuenta: ")
        clave = input("Cree su clave: ")

        usuarios[cuenta] = {
            "identificacion": identificacion,
            "nombre": nombre,
            "apellido": apellido,
            "clave": clave,
            "saldo": 1000000.0,
            "movimientos": []
        }

    while True:

        print("\n" + "=" * 35)
        print("        INICIO SESIÓN")
        print("=" * 35)

        cuenta_login = input("Ingrese su cuenta: ")
        clave_login = input("Ingrese su clave: ")

        if cuenta_login in usuarios:

            if usuarios[cuenta_login]["clave"] == clave_login:

                print("\n" + "=" * 40)
                print("         BANCO S&S")
                print("=" * 40)

                print(f"\nBIENVENIDO: {usuarios[cuenta_login]['nombre']} {usuarios[cuenta_login]['apellido']}")
                print(f"CUENTA: {cuenta_login}")

                while True:

                    print("\n" + "=" * 35)
                    print("           MENÚ")
                    print("=" * 35)

                    print("1. Retiros")
                    print("2. Consulta")
                    print("3. Transferencias")
                    print("4. Movimientos")
                    print("5. Cambiar clave")
                    print("6. Cerrar sesión")
                    print("7. Salir")

                    op = input("\nSeleccione una opción: ")

                    if op == "1":

                        retirar = float(input("\nValor a retirar: $"))

                        if retirar <= usuarios[cuenta_login]["saldo"]:

                            usuarios[cuenta_login]["saldo"] -= retirar

                            usuarios[cuenta_login]["movimientos"].append(
                                f"-${retirar:,.2f} Retiro"
                            )

                            print("\nRetiro exitoso")

                            fecha = datetime.now()

                            recibo = f"""


ATM: 001
Cuenta: {cuenta_login}

Fecha: {fecha.strftime("%d/%m/%Y")}
Hora: {fecha.strftime("%I:%M %p")}

Retiro: -${retirar:,.2f}

Saldo disponible:
${usuarios[cuenta_login]["saldo"]:,.2f}

GRACIAS POR USAR NUESTRO CAJERO
====================================
"""

                            print(recibo)

                            with open("recibo.txt", "w", encoding="utf-8") as archivo:
                                archivo.write(recibo)

                        else:
                            print("\nSaldo insuficiente")

                    elif op == "2":

                        print("\n" + "=" * 35)
                        print("      CONSULTA DE SALDO")
                        print("=" * 35)

                        print(f"\nSaldo disponible:")
                        print(f"${usuarios[cuenta_login]['saldo']:,.2f}")

                    elif op == "3":

                        cuenta_destino = input("\nCuenta destino: ")

                        if cuenta_destino in usuarios:

                            monto = float(input("Valor a transferir: $"))

                            if monto <= usuarios[cuenta_login]["saldo"]:

                                usuarios[cuenta_login]["saldo"] -= monto

                                usuarios[cuenta_destino]["saldo"] += monto

                                usuarios[cuenta_login]["movimientos"].append(
                                    f"-${monto:,.2f} Transferencia enviada a {cuenta_destino}"
                                )

                                usuarios[cuenta_destino]["movimientos"].append(
                                    f"+${monto:,.2f} Transferencia recibida"
                                )

                                print("\nTransferencia exitosa")

                                print(f"\nSaldo restante:")
                                print(f"${usuarios[cuenta_login]['saldo']:,.2f}")

                            else:
                                print("\nSaldo insuficiente")

                        else:
                            print("\nLa cuenta destino no existe")

                    elif op == "4":

                        print("\n" + "=" * 35)
                        print("         MOVIMIENTOS")
                        print("=" * 35)

                        if len(usuarios[cuenta_login]["movimientos"]) == 0:

                            print("\nNo hay movimientos")

                        else:

                            for movimiento in usuarios[cuenta_login]["movimientos"]:
                                print("-", movimiento)

                    elif op == "5":

                        nueva_clave = input("\nIngrese nueva clave: ")

                        usuarios[cuenta_login]["clave"] = nueva_clave

                        print("\nClave actualizada correctamente")
                        print("Debe iniciar sesión nuevamente")
                        break

                    elif op == "6":

                        print("\nSesión cerrada")
                        break

                    elif op == "7":

                        print("\nGracias por usar CAJERO S&S")
                        return

                    else:
                        print("\nOpción inválida")

            else:
                print("\nClave incorrecta")

        else:
            print("\nCuenta no encontrada")

menu_cajero()