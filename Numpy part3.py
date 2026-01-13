import matplotlib.pyplot as plt
from numpy import random
import numpy as np
import seaborn as sns
# another way to import random is import random


#randint()
x = random.randint(100,110) # prints the random integer which is within the limit
print(x)

x = random.rand()
print(x)  # returns the random float between 0 - 1
y = random.randint(100,size=(5))
print(y) # creating a 1 D array
y = random.randint(100,size=(5,2))
print(y) # generate the 2 D with the five rows and two columns
x = random.choice([3, 5, 7, 9])
print(x)

x = random.choice([3, 5, 7, 9], p=[0.1, 0.3, 0.6, 0.0], size=(10)) # it  is a probability density function
print(x)


# RANDOM PERMUTATION :
arr = np.array([1,2,3,4,5])
random.shuffle(arr) # used to change the position of the elements
print(arr)

# generating the permutation of array :
print(random.permutation(arr)) # rearrange the array

# Normal Distribution : Gaussian Distribution
# it has three parameters


#  loc - (Mean) where the peak of the bell exists.
#
#  scale - (Standard Deviation) how flat the graph distribution should be.
#
#  size - The shape of the returned array.

x = random.normal(size=(2, 3))
print(x)

y = random.normal(loc=1, scale=2, size=(2, 3))
print(y)

# Binomial Distribution:

#  It describes the outcome of binary scenarios, e.g. toss of a coin, it will either be head or tails.
#  It has three parameters:
#  n - number of trials.
#  p - probability of occurrence of each trial (e.g. for toss of a coin 0.5 each).
#  size - The shape of the returned array.


# 10 trials for coin toss generate 10 data points
x = random.binomial(n=10, p=0.5, size=10)
print(x)

# poisson distribution : Discrete Distribution.

#  it estimates how many times an event can happen in a specified time.
#  lam - rate or known number of occurrences e.g. 2 for above problem.
#  size - The shape of the returned array.

x = random.poisson(lam=2, size=10)
print(x)

# Uniform Distribution :
#  Used to describe probability where every event has equal chances of occuring.
#  example :  Generation of random numbers.
#  it has three parameters:
#  Low - lower bound - default 0.0
#  high - upper bound - default 1.0
#  Size - The shape of the returned array

x = random.uniform(size=(2, 3))
print(x)

