from abc import ABC, abstractmethod

# =====================================================
# Завдання 1 — SRP (Single Responsibility Principle)
# =====================================================

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def create_user(self):
        print(f"Користувач {self.name} створений")

    def update_user(self, new_name, new_email):
        self.name = new_name
        self.email = new_email
        print("Дані користувача оновлено")

    def delete_user(self):
        print(f"Користувача {self.name} видалено")


# =====================================================
# Завдання 2 — OCP (Open/Closed Principle)
# =====================================================

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h


class AreaCalculator:
    def calculate(self, shape: Shape):
        return shape.area()


# =====================================================
# Завдання 3 — LSP (Liskov Substitution Principle)
# =====================================================

class Figure(ABC):
    @abstractmethod
    def area(self):
        pass


class Square(Figure):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


class CircleLSP(Figure):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r * self.r


# =====================================================
# Завдання 4 — ISP (Interface Segregation Principle)
# =====================================================

class Printable(ABC):
    @abstractmethod
    def print_doc(self):
        pass


class Scannable(ABC):
    @abstractmethod
    def scan_doc(self):
        pass


class Copyable(ABC):
    @abstractmethod
    def copy_doc(self):
        pass


class Printer(Printable):
    def print_doc(self):
        print("Друкую документ...")


class Scanner(Scannable):
    def scan_doc(self):
        print("Сканую документ...")


class Copier(Copyable):
    def copy_doc(self):
        print("Копіюю документ...")


# =====================================================
# Завдання 5 — DIP (Dependency Inversion Principle)
# =====================================================

class MessageSender(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailSender(MessageSender):
    def send(self, message):
        print("Email відправлено:", message)


class TelegramSender(MessageSender):
    def send(self, message):
        print("Telegram повідомлення:", message)


class NotificationService:
    def __init__(self, sender: MessageSender):
        self.sender = sender

    def notify(self, text):
        self.sender.send(text)


if __name__ == "__main__":
    # SRP
    user = User("Костя", "k@example.com")
    user.create_user()
    user.update_user("Віталій", "v@example.com")
    user.delete_user()

    # OCP
    calc = AreaCalculator()
    print("Площа кола:", calc.calculate(Circle(5)))
    print("Площа прямокутника:", calc.calculate(Rectangle(4, 6)))

    # LSP
    figures = [Square(4), CircleLSP(3)]
    for f in figures:
        print("Площа фігури:", f.area())

    # ISP
    printer = Printer()
    scanner = Scanner()
    copier = Copier()

    printer.print_doc()
    scanner.scan_doc()
    copier.copy_doc()

    # DIP
    email_notifier = NotificationService(EmailSender())
    telegram_notifier = NotificationService(TelegramSender())

    email_notifier.notify("Привіт!")
    telegram_notifier.notify("Це Telegram!")
