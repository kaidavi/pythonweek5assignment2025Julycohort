# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage  # private attribute (encapsulation)

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def get_storage(self):
        return f"Storage: {self.__storage}GB"

# Child class (inheritance + polymorphism)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # inherit from Smartphone
        self.gpu = gpu

    def call(self, number):  # polymorphism (overrides parent method)
        print(f"{self.brand} {self.model} (Gaming Edition) is calling {number} with enhanced voice chat! 🎮")

    def play_game(self, game):
        print(f"Playing {game} smoothly with GPU: {self.gpu} ⚡")

# Usage
phone1 = Smartphone("Samsung", "Galaxy S23", 256)
gaming_phone = GamingSmartphone("Asus", "ROG Phone 7", 512, "Adreno 740")

phone1.call("123-456-789")
print(phone1.get_storage())

gaming_phone.call("987-654-321")
gaming_phone.play_game("PUBG Mobile")
