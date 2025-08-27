from animals import Dog, Bird, Fish, Snake

print(" WELCOME TO THE ANIMAL ZOO!")
print("=" * 30)

animals = [
    Dog("Rex"),
    Bird("Robin"),
    Fish("Goldie"),
    Snake("Slither")
]

print("Watch how each animal moves:")
print("-" * 30)

for animal in animals:
    print(animal.move())

print("\nNow let's hear them speak:")
print("-" * 30)

for animal in animals:
    print(animal.speak())

print("\n" + "=" * 30)
print("That's polymorphism in action!")
print("Same method names, different behaviors!")
