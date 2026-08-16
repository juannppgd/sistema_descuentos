class producto:
    def __init__(self, nombre, precio):

        self.__nombre = nombre
        self.__precio = precio


    def get_nombre(self):
        return self.__nombre
    def get_precio(self):
        return self.__precio
    def aplicar_descuento(self, porcentaje):

        if 0 <= porcentaje <= 100:
            descuento = self.__precio * (porcentaje / 100)
            return self.__precio - descuento
        else:
            raise ValueError("porcentaje dcto incorrecto")

class productoDigital(producto):
    def __init__(self, nombre, precio, tamano):
        super().__init__(nombre, precio)
        self.tamano = tamano
    def aplicar_descuento(self, porcentaje):
        porcentaje_ajustado = max(10, min(porcentaje, 50))
        return super().aplicar_descuento(porcentaje_ajustado)

class productoFisico(producto):
    def __init__(self, nombre, precio, peso):
        super().__init__(nombre, precio)
        self.peso = peso
    def aplicar_descuento(self, porcentaje):
        if porcentaje > 30:
            porcentaje = 30
        return super().aplicar_descuento(porcentaje)

def demo_dcto():

    productos = [
        productoDigital("libro digital", 10, 5),
        productoFisico("celular", 80,5),
        productoFisico("tablet", 60, 7),
        productoDigital("software", 99, 15)
    ]

    for producto in productos:
        precio_original = producto.get_precio()
        precio_descuento = producto.aplicar_descuento(20)
        print(f"{producto.get_nombre()}: {precio_original} final con dcto: {precio_descuento}")

demo_dcto()