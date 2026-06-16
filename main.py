pasta = ("pasta arribiata", "italian", "£10", "medium")
biryani = ("chicken biriyani", "indian", "£15", "hard")

print("Recipe 1: ", pasta)
print("Name: ", pasta[0])
print("Cusine: ", pasta[1])
print("Difficulty: ", pasta[-1])

print("Pasta details (sliced) :", pasta[1:3])

for detail in pasta:
    print(" - ", detail)