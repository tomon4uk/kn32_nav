class MyName:
    """Клас для демонстрації атрибутів і методів Python ООП."""

    total_names = 0

    def __init__(self, name=None) -> None:
        """Створює користувача або позначає Anonymous для name=None."""
        if name is None:
            name = "Anonymous"

        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком!")
        if not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        self.name = name.capitalize()
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        """Повертає текстове представлення імені."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає адресу електронної пошти за доменом за замовчуванням."""
        return self.create_email()

    def create_email(self, domain="itcollege.lviv.ua") -> str:
        """Створює адресу у форматі name@domain."""
        return f"{self.name.lower()}@{domain}"

    @classmethod
    def anonymous_user(cls):
        """Створює об'єкт з автоматичною назвою Anonymous."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Повертає передане привітання або стандартний текст."""
        return f"You say: {message}"

    def name_length(self) -> int:
        """Повертає кількість літер у імені."""
        return len(self.name)

    @property
    def full_name(self) -> str:
        """Повертає повне представлення користувача."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def save_to_file(self, filename="users.txt") -> None:
        """Додає повний запис користувача у текстовий файл."""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")


print("Розпочинаємо створювати об'єкти!")

names = ("Bohdan", "Marta", None, "zakhar")
all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print(f"""{">*<"*20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is {type(me.create_email)} call: {me.create_email("example.com")}
This is static {type(MyName.say_hello)} with defaults: {me.say_hello("Вітаю з ООП!")}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
Name length: {me.name_length()}
Full name: {me.full_name}
{"<*>"*20}""")

print(f"We are done. We create {MyName.total_names} names! Why {MyName.total_names}?")

for me in all_names.values():
    me.save_to_file()

try:
    MyName("123Zakhar")
except ValueError as error:
    print(error)
