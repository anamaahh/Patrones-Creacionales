# El patron de diseño de abstract aquí se utiliza para producir líneas completas como Premium, Estándar y Económica, garantizando que cada producto de la misma familia comparta características coherentes.
from abc import ABC, abstractmethod
from product import Computer, Phone, Tablet
from typing import Dict

class LineFactory(ABC):
    """
    Abstract Factory: crea familia completa (computer, phone, tablet).
    """
    @abstractmethod
    def create_computer(self, name: str) -> Computer:
        ...

    @abstractmethod
    def create_phone(self, name: str) -> Phone:
        ...

    @abstractmethod
    def create_tablet(self, name: str) -> Tablet:
        ...

# Implementaciones concretas: Premium / Estándar / Económica
class PremiumFactory(LineFactory):
    def create_computer(self, name: str) -> Computer:
        specs = {"CPU": "Intel i9 / Ryzen 9", "RAM": "32GB", "Storage": "1TB NVMe", "GPU": "Top-tier"}
        price = 2500.0
        return Computer(name=name, family="Premium", specs=specs, price=price)

    def create_phone(self, name: str) -> Phone:
        specs = {"SoC": "Top-tier", "RAM": "12GB", "Storage": "256GB", "Camera": "Pro"}
        price = 1200.0
        return Phone(name=name, family="Premium", specs=specs, price=price)

    def create_tablet(self, name: str) -> Tablet:
        specs = {"SoC": "Top-tier", "RAM": "8GB", "Storage": "256GB", "Screen": "OLED 11\""}
        price = 1000.0
        return Tablet(name=name, family="Premium", specs=specs, price=price)

class StandardFactory(LineFactory):
    def create_computer(self, name: str) -> Computer:
        specs = {"CPU": "Intel i5 / Ryzen 5", "RAM": "16GB", "Storage": "512GB SSD", "GPU": "Mid-tier"}
        price = 1100.0
        return Computer(name=name, family="Estándar", specs=specs, price=price)

    def create_phone(self, name: str) -> Phone:
        specs = {"SoC": "Mid-tier", "RAM": "6GB", "Storage": "128GB", "Camera": "Good"}
        price = 500.0
        return Phone(name=name, family="Estándar", specs=specs, price=price)

    def create_tablet(self, name: str) -> Tablet:
        specs = {"SoC": "Mid-tier", "RAM": "4GB", "Storage": "128GB", "Screen": "LCD 10\""}
        price = 450.0
        return Tablet(name=name, family="Estándar", specs=specs, price=price)

class EconomicFactory(LineFactory):
    def create_computer(self, name: str) -> Computer:
        specs = {"CPU": "Intel i3 / Ryzen 3", "RAM": "8GB", "Storage": "256GB SSD", "GPU": "Integrated"}
        price = 600.0
        return Computer(name=name, family="Económica", specs=specs, price=price)

    def create_phone(self, name: str) -> Phone:
        specs = {"SoC": "Entry-level", "RAM": "3GB", "Storage": "32GB", "Camera": "Basic"}
        price = 150.0
        return Phone(name=name, family="Económica", specs=specs, price=price)

    def create_tablet(self, name: str) -> Tablet:
        specs = {"SoC": "Entry-level", "RAM": "2GB", "Storage": "32GB", "Screen": "LCD 8\""}
        price = 120.0
        return Tablet(name=name, family="Económica", specs=specs, price=price)
