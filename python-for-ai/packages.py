
#import entire module 
import math 
result = math.sqrt(25)


#import specific functions
from math import sqrt, pi 
result = sqrt(36)
area = pi * (5 ** 2)  # Area of a circle with radius


#import with alias
import pandas as pd
data = {
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "age": [28, 34, 23, 45, 30],
    "city": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
}
df = pd.DataFrame(data)
df 