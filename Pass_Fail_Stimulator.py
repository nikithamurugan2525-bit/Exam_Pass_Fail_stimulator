from pandas.core.apply import normalize_keyword_aggregation

print("\n \n -----------Exam Pass / Fail Probability Stimulator------------------------ ")

# calculating the students Exam Pass or Fail Probability Stimulator

import numpy as np
from numpy import random

# “If a student has a 70% chance of answering questions correctly, what are the chances they will pass?”

Total_question = 50
probability  = 0.5
pass_mark = 25
Students = 10000

# binomial Distribution :
scores = np.random.binomial(Total_question,probability,Students)
passed = ( scores <= pass_mark )
pass_probability = np.mean(passed)
fail_probability = 1 - pass_probability

print("\n Scores :\n \n ",scores)
print("\n \n The probability of passing \n \n :",pass_probability)
print("\n \n The probability of fail \n \n : \n ",fail_probability)


mean = np.mean(scores)
std = np.std(scores)

normal_distribution = np.random.normal(mean,std,Students)

print("\n ---- Normal Distriution -----\n \n")
print("\n The average score :\n ",mean)
print("\n The Standard deviation\n  :",std)
print("\n Normal Distribution value\n  :",normal_distribution)
