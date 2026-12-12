print("Hello")
def function(text):
     print(len(text))
function("Hello")
def calc(a: int,b:int):
    return a**b
print(calc(5,2))
import numpy as np
# From a Python list
arr_1d = np.array([1, 2, 3, 4, 5])
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])

# Using built-in functions
zeros = np.zeros((2, 3))          # 2x3 array of 0s
range_arr = np.arange(0, 10, 2)   # [0, 2, 4, 6, 8]
lin_arr = np.linspace(0, 1, 5)    # 5 evenly spaced numbers from 0 to 1
print(lin_arr)
print(range_arr)
print(zeros)

      
data = [
    ["Nom", "Âge", "Ville"],
    ["Alice", 25, "Paris"],
    ["Bob", 30, "Lyon"]
]

for row in data:
    print(f"{row[0]:<10} | {row[1]:<5} | {row[2]:<10}")
