usuarios = []

ventas_restaurante = [
    {"idVenta": 1, "nombreCliente": "Carlos Mejia", "numeroMesa": 3, "platoPrincipal": "Bandeja paisa", "valorConsumo": 28000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
    {"idVenta": 2, "nombreCliente": "Laura Torres", "numeroMesa": 7, "platoPrincipal": "Ajiaco", "valorConsumo": 22000, "metodoPago": "TARJETA", "estadoPedido": "ENTREGADO"},
    {"idVenta": 3, "nombreCliente": "Juan Restrepo", "numeroMesa": 1, "platoPrincipal": "Arroz con pollo", "valorConsumo": 18500, "metodoPago": "TRANSFERENCIA", "estadoPedido": "PENDIENTE"},
    {"idVenta": 4, "nombreCliente": "Maria Lopez", "numeroMesa": 5, "platoPrincipal": "Cazuela de frijoles", "valorConsumo": 15000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
    {"idVenta": 5, "nombreCliente": "Andres Gomez", "numeroMesa": 2, "platoPrincipal": "Sancocho", "valorConsumo": 25000, "metodoPago": "TARJETA", "estadoPedido": "ENTREGADO"},
    {"idVenta": 6, "nombreCliente": "Sofia Herrera", "numeroMesa": 9, "platoPrincipal": "Empanadas", "valorConsumo": 9000, "metodoPago": "EFECTIVO", "estadoPedido": "PENDIENTE"},
    {"idVenta": 7, "nombreCliente": "Diego Ramirez", "numeroMesa": 4, "platoPrincipal": "Fritanga", "valorConsumo": 35000, "metodoPago": "TARJETA", "estadoPedido": "ENTREGADO"},
    {"idVenta": 8, "nombreCliente": "Valentina Cruz", "numeroMesa": 6, "platoPrincipal": "Tamales", "valorConsumo": 16000, "metodoPago": "TRANSFERENCIA", "estadoPedido": "ENTREGADO"},
    {"idVenta": 9, "nombreCliente": "Miguel Vargas", "numeroMesa": 8, "platoPrincipal": "Mondongo", "valorConsumo": 20000, "metodoPago": "EFECTIVO", "estadoPedido": "PENDIENTE"},
    {"idVenta": 10, "nombreCliente": "Daniela Ospina", "numeroMesa": 10, "platoPrincipal": "Caldo de costilla", "valorConsumo": 12000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
]


def registrar_usuario():
    print("\n-- Registro --")
    correo = input("correo: ")
    for u in usuarios:
        if u["correo"] == correo:
            print("ese correo ya existe")
            return
    password = input("password: ")
    usuarios.append({"correo": correo, "password": password})
    print("usuario creado!")


def iniciar_sesion():
    print("\n-- Login --")
    intentos = 0
    while intentos < 4:
        correo = input("correo: ")
        password = input("password: ")
        for u in usuarios:
            if u["correo"] == correo and u["password"] == password:
                print("Login exitoso")
                return True
        intentos += 1
        print(f"Credenciales incorrectas. Intentos restantes: {4 - intentos}")
    print("Cuenta bloqueada temporalmente")
    return False


def mostrar_ventas():
    print()
    for v in ventas_restaurante:
        print(f"[{v['idVenta']}] {v['nombreCliente']} - Mesa {v['numeroMesa']} - {v['platoPrincipal']} - ${v['valorConsumo']} - {v['metodoPago']} - {v['estadoPedido']}")


def ordenar_ventas():
    ventas_restaurante.sort(key=lambda x: x["valorConsumo"])
    print("ventas ordenadas por valor:")
    mostrar_ventas()


def buscar_venta():
    id_buscar = int(input("ID a buscar: "))
    for v in ventas_restaurante:
        if v["idVenta"] == id_buscar:
            print(v)
            return
    print("no se encontro")


def eliminar_venta():
    id_eliminar = int(input("ID a eliminar: "))
    for i, v in enumerate(ventas_restaurante):
        if v["idVenta"] == id_eliminar:
            ventas_restaurante.pop(i)
            print("venta eliminada")
            return
    print("no se encontro")


def agregar_venta():
    nuevo_id = ventas_restaurante[-1]["idVenta"] + 1
    nombre = input("nombre cliente: ")
    mesa = int(input("mesa: "))
    plato = input("plato: ")
    valor = float(input("valor: "))
    pago = input("metodo pago (EFECTIVO/TARJETA/TRANSFERENCIA): ").upper()
    estado = input("estado (ENTREGADO/PENDIENTE): ").upper()
    ventas_restaurante.append({
        "idVenta": nuevo_id,
        "nombreCliente": nombre,
        "numeroMesa": mesa,
        "platoPrincipal": plato,
        "valorConsumo": valor,
        "metodoPago": pago,
        "estadoPedido": estado
    })
    print("venta agregada!")


def menu():
    while True:
        print("\n1. ver ventas")
        print("2. ordenar ventas")
        print("3. buscar venta")
        print("4. eliminar venta")
        print("5. agregar venta")
        print("6. salir")
        op = input("opcion: ")
        if op == "1":
            mostrar_ventas()
        elif op == "2":
            ordenar_ventas()
        elif op == "3":
            buscar_venta()
        elif op == "4":
            eliminar_venta()
        elif op == "5":
            agregar_venta()
        elif op == "6":
            break


# inicio
while True:
    print("\n1. registrarse")
    print("2. iniciar sesion")
    print("3. salir")
    op = input("opcion: ")
    if op == "1":
        registrar_usuario()
    elif op == "2":
        if iniciar_sesion():
            menu()
    elif op == "3":
        break
