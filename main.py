from abc import ABC, abstractmethod

class Order:
    def __init__(self, items: list[str]):
        self.items = items

class OrderRepository:
    def save(self, order: Order):
        print(f"Збереження замовлення {order.items} у БД")


class Discount(ABC):
    @abstractmethod
    def apply(self, price: float) -> float:
        pass

class RegularDiscount(Discount):
    def apply(self, price: float) -> float:
        return price * 0.9

class VipDiscount(Discount):
    def apply(self, price: float) -> float:
        return price * 0.7


class Bird(ABC):
    @abstractmethod
    def move(self):
        pass

class Sparrow(Bird):
    def move(self):
        print("Горобець летить")

class Penguin(Bird):
    def move(self):
        print("Пінгвін пливе")


class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass

class HumanWorker(Workable, Eatable):
    def work(self):
        print("Людина працює")

    def eat(self):
        print("Людина обідає")

class RobotWorker(Workable):
    def work(self):
        print("Робот працює")


class MessageSender(ABC):
    @abstractmethod
    def send(self, text: str):
        pass

class EmailSender(MessageSender):
    def send(self, text: str):
        print(f"Email: {text}")

class NotificationService:
    def __init__(self, sender: MessageSender):
        self.sender = sender

    def notify(self, text: str):
        self.sender.send(text)
