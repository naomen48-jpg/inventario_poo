class Inventario:
    """
    Clase encargada de gestionar la lista de productos.
    Usa una lista como estructura principal de almacenamiento.
    """

    def __init__(self):
        self._productos = []

    def _buscar_por_id(self, id_producto):
        for p in self._productos:
            if p.get_id() == id_producto:
                return p
        return None

    def agregar_producto(self, producto):
        if self._buscar_por_id(producto.get_id()) is not None:
            print("Ya existe un producto con ese ID")
            return False

        self._productos.append(producto)
        print("Producto agregado correctamente")
        return True

    def eliminar_producto(self, id_producto):
        producto = self._buscar_por_id(id_producto)
        if producto:
            self._productos.remove(producto)
            print("Producto eliminado")
            return True
        else:
            print("Producto no encontrado")
            return False

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        producto = self._buscar_por_id(id_producto)
        if not producto:
            print("Producto no encontrado")
            return False

        if nueva_cantidad is not None:
            producto.set_cantidad(nueva_cantidad)

        if nuevo_precio is not None:
            producto.set_precio(nuevo_precio)

        print("Producto actualizado")
        return True

    def buscar_por_nombre(self, texto):
        resultados = []
        texto = texto.lower()
        for p in self._productos:
            if texto in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    def listar_productos(self):
        if not self._productos:
            print("Inventario vacío")
            return

        print("\n===== INVENTARIO =====")
        for p in self._productos:
            print(p)
