from abc import ABC, abstractmethod

class Transport(ABC):
    @abstractmethod
    def deliver(self):
        pass

class Truck(Transport):
    def deliver(self):
        return "Доставка по земле (грузовик) - 5 дней"

class Ship(Transport):
    def deliver(self):
        return "Доставка по морю (корабль) - 15 дней"

class Plane(Transport):
    def deliver(self):
        return "Доставка по воздуху (самолёт) - 1 день"

class Logistics(ABC):
    @abstractmethod
    def factory_method(self) -> Transport:
        pass
    
    def plan_delivery(self) -> str:
        transport = self.factory_method()
        result = f"Логистика: План перевозки использует {transport.deliver()}"
        return result
    
class RoadLogistics(Logistics):
    def factory_method(self) -> Transport:
        return Truck()

class SeaLogistics(Logistics):
    def factory_method(self) -> Transport:
        return Ship()

class AirLogistics(Logistics):
    def factory_method(self) -> Transport:
        return Plane()

def client_delivery(logistics: Logistics):
    print(logistics.plan_delivery())

def main():
    print("Тестирование системы доставки")
    print("\nЗаказ с наземной доставкой:")
    client_delivery(RoadLogistics())
    print("\nЗаказ с морской доставкой:")
    client_delivery(SeaLogistics())
    print("\nЗаказ с авиадоставкой:")
    client_delivery(AirLogistics())

if __name__ == "__main__":
    main()