import random

random.seed(3)
platos = ["sopa", "arroz", "pasta", "tortilla"]
print(random.choice(platos))
print(random.sample(platos, 2))
random.shuffle(platos)
print(platos)