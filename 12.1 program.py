class Animal:
     def sound(self):
                          pass
class cat(Animal):
    def sound(self):
            print("meow")
class dog (Animal):
    def sound(self):
               print("woof")
def make_sound(animal):
              animal.sound()
cat=cat()
dog=dog()
make_sound(cat)
make_sound(dog)
