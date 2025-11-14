from product import Computer, Phone, Tablet

#Con el patron builder podemos crear productos personalizados paso a paso

class ProductBuilder:
    def __init__(self, product_class):
        self.product_class = product_class
        self.reset()

    def reset(self):
        self.name = "Custom"
        self.family = "Personalizado"
        self.specs = {}
        self.price = 0.0

    # Métodos para agregar partes
    def set_name(self, name):
        self.name = name
        return self

    def set_family(self, family):
        self.family = family
        return self

    def add_spec(self, key, value):
        self.specs[key] = value
        return self

    def set_price(self, price):
        self.price = price
        return self

    # Construcción final
    def build(self):
        product = self.product_class(
            name=self.name,
            family=self.family,
            specs=self.specs,
            price=self.price
        )
        self.reset()
        return product

# Builders concretos
class ComputerBuilder(ProductBuilder):
    def __init__(self):
        super().__init__(Computer)

class PhoneBuilder(ProductBuilder):
    def __init__(self):
        super().__init__(Phone)

class TabletBuilder(ProductBuilder):
    def __init__(self):
        super().__init__(Tablet)
