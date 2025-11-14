# product.py
from dataclasses import dataclass, field
from typing import Dict
import copy
from abc import ABC, abstractmethod

@dataclass
class Product(ABC):
    """
    Clase base abstracta de productos.
    Implementa PROTOTYPE mediante clone().
    """
    name: str
    product_type: str
    family: str
    specs: Dict[str, str] = field(default_factory=dict)
    price: float = 0.0

    def clone(self):
        return copy.deepcopy(self)

    @abstractmethod
    def describe(self):
        pass

    def __str__(self):
        specs = ", ".join(f"{k}: {v}" for k, v in self.specs.items())
        return f"{self.family} {self.product_type} '{self.name}' - ${self.price:.2f} [{specs}]"


# --- CLASES HIJAS (ARREGLADAS) ---

@dataclass
class Computer(Product):
    product_type: str = field(init=False, default="Computadora")

    def describe(self):
        return f"Computadora '{self.name}' ({self.family}) - ${self.price}"


@dataclass
class Phone(Product):
    product_type: str = field(init=False, default="Teléfono")

    def describe(self):
        return f"Teléfono '{self.name}' ({self.family}) - ${self.price}"


@dataclass
class Tablet(Product):
    product_type: str = field(init=False, default="Tableta")

    def describe(self):
        return f"Tableta '{self.name}' ({self.family}) - ${self.price}"
