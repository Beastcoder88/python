info = {"Carla", 19, False, 5.9, 19}
print(info)
info = {"Carla", 19, False, 5.9}
for item in info:
    print(item)
# w = {} dict type
w = set()
print(type(w))
# union and update
cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities3 = cities.union(cities2)
# print(cities3)
# cities.update(cities2)
# print(cities)
# intersection and intersection update
# cities3 = cities.intersection(cities2)
# print(cities3)
# cities.intersection_update(cities2)
# print(cities)
# cities3 = cities.symmetric_difference(cities2)
# print(cities3)
cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Seoul", "Kabul", "Delhi"}
print(cities.difference(cities2))