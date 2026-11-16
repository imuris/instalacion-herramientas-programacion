inventario = {
    "P001": {"nombre": "Laptop", "precio": 12000, "stock": 3},
    "P002": {"nombre": "Mouse", "precio": 250, "stock": 10},
    "P003": {"nombre": "Teclado", "precio": 650, "stock": 4},
    "P004": {"nombre": "Monitor", "precio": 3500, "stock": 8},
    "P005": {"nombre": "Audifonos", "precio": 450, "stock": 2}
}

total = 0

for codigo in inventario:
    producto = inventario[codigo]
    total += producto["precio"] * producto["stock"]

mayor = max(inventario, key=lambda codigo: inventario[codigo]["precio"])
menor = min(inventario, key=lambda codigo: inventario[codigo]["precio"])

print("----- INVENTARIO DE PRODUCTOS -----")

print("Valor total del inventario:", total)

print("\nProducto más caro:")
print("Nombre:", inventario[mayor]["nombre"])
print("Precio:", inventario[mayor]["precio"])

print("\nProducto más barato:")
print("Nombre:", inventario[menor]["nombre"])
print("Precio:", inventario[menor]["precio"])

print("\nProductos con stock bajo:")

for codigo in inventario:
    if inventario[codigo]["stock"] < 5:
        print("Producto:", inventario[codigo]["nombre"])
        print("Stock:", inventario[codigo]["stock"])