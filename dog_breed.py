class Dog:
    species = "Dog"
    def __init__(self, breed):
        self.breed = breed
d1 = Dog("German Shepherd")
d2 = Dog("pitbull")
print(d1.species, d1.breed)
print(d2.species, d2.breed)