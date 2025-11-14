# main.py
"""
Pruebas de todos los patrones del sistema:
- Singleton
- Factory Method
- Abstract Factory
- Prototype
- Builder
"""

from config import Config
from factory_method import ComputerFactory, PhoneFactory, TabletFactory
from abstract_method import PremiumFactory, StandardFactory, EconomicFactory
from builder import ComputerBuilder, PhoneBuilder, TabletBuilder


def demo_singleton():
    print("=== Singleton ===")
    c1 = Config()
    c2 = Config()
    c1.set(debug=True, env="dev")
    print("c1:", c1)
    print("c2:", c2)
    print("¿Es la misma instancia?", c1 is c2)
    print()


def demo_factory_method():
    print("=== Factory Method ===")
    f_comp = ComputerFactory()
    f_phone = PhoneFactory()

    pc = f_comp.create("WorkPro", "Estándar", {"CPU": "i5", "RAM": "16GB"}, 900)
    ph = f_phone.create("MegaPhone", "Premium", {"SoC": "SnapX"}, 800)

    print(pc)
    print(ph)
    print()


def demo_abstract_factory():
    print("=== Abstract Factory ===")
    premium = PremiumFactory()
    standard = StandardFactory()

    pc_premium = premium.create_computer("UltraX")
    phone_standard = standard.create_phone("NormalPhone")

    print(pc_premium)
    print(phone_standard)
    print()


def demo_prototype():
    print("=== Prototype ===")
    factory = PremiumFactory()
    original = factory.create_computer("UltraX")

    clone = original.clone()
    clone.name = "UltraX - Copia"
    clone.specs["Storage"] = "2TB"

    print("Original:", original)
    print("Clone:", clone)
    print("¿Cambió el original?", original.specs != clone.specs)
    print()


def demo_builder():
    print("=== Builder ===")

    builder = ComputerBuilder()
    custom_pc = (
        builder
        .set_name("CustomPC Gamer")
        .set_family("Personalizado")
        .add_spec("CPU", "Ryzen 7")
        .add_spec("RAM", "32GB")
        .add_spec("GPU", "RTX 4070")
        .set_price(1800)
        .build()
    )

    print("PC construido con Builder:")
    print(custom_pc)
    print()


def main():
    demo_singleton()
    demo_factory_method()
    demo_abstract_factory()
    demo_prototype()
    demo_builder()
    print("Demostraciones finalizadas.")


if __name__ == "__main__":
    main()
