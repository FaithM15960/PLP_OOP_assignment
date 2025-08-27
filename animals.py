class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        return "This animal moves in some way"
    
    def speak(self):
        return f"My name is {self.name}"

class Dog(Animal):
    def move(self):
        return f"{self.name} runs on four legs! "
    
    def speak(self):
        return f"{self.name} says: Woof! Woof! "

class Bird(Animal):
    def move(self):
        return f"{self.name} flies in the sky! 🕊"
    
    def speak(self):
        return f"{self.name} says: Tweet! Tweet! "

class Fish(Animal):
    def move(self):
        return f"{self.name} swims in the water! "
    
    def speak(self):
        return f"{self.name} says: Glub! Glub! "

class Snake(Animal):
    def move(self):
        return f"{self.name} slithers on the ground! "
    
    def speak(self):
        return f"{self.name} says: Hiss! Hiss! "

print("=== ANIMAL MOVEMENT SHOWCASE ===")
print("=" * 35)

buddy = Dog("Buddy")
tweety = Bird("Tweety")
nemo = Fish("Nemo")
slinky = Snake("Slinky")

print(buddy.move())
print(tweety.move())
print(nemo.move())
print(slinky.move())
print()

print(buddy.speak())
print(tweety.speak())
print(nemo.speak())
print(slinky.speak())
