from animal import Animal, Cat, Dog


my_cat = Cat("Fluffy")
my_dog = Dog("Luna")

neighbours_dog = Dog("Rex")

my_dog.dog_sees(neighbours_dog)
my_dog.dog_sees(my_cat)
my_cat.cat_sees(my_dog)