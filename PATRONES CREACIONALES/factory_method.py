# El patron factory en este sistema se usa para generar productos específicos (Computadora, Teléfono, Tableta) de forma ordenada y extensible, evitando instanciar clases directamente.
from abc import ABC, abstractmethod
from product import Computer, Phone, Tablet
from typing import Dict

class ProductFactory(ABC):
    """
    Factory Method: definimos creator abstracto con método factory.
    Subclases crean productos concretos.
    """
    @abstractmethod
    def create(self, name: str, family: str, specs: Dict[str, str], price: float):
        pass

class ComputerFactory(ProductFactory):
    def create(self, name: str, family: str, specs: Dict[str, str], price: float) -> Computer:
        return Computer(name=name, family=family, specs=specs, price=price)

class PhoneFactory(ProductFactory):
    def create(self, name: str, family: str, specs: Dict[str, str], price: float) -> Phone:
        return Phone(name=name, family=family, specs=specs, price=price)

class TabletFactory(ProductFactory):
    def create(self, name: str, family: str, specs: Dict[str, str], price: float) -> Tablet:
        return Tablet(name=name, family=family, specs=specs, price=price)
