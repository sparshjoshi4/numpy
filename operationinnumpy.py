import numpy as np 
height = [45,23,10,56,41,22,10,22]
weight = [11,56,85,71,25,10,20,86]
height = np.array(height)
weight = np.array(weight)
# print(type(height))
# print(height.size)
print(height)
print(weight)

height_m = height*0.025
weight_kg = weight*0.45
print(height_m)
print(weight_kg)

bmi = weight_kg / (height_m ** 2)
print(bmi)