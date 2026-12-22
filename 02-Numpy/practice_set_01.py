import numpy as np

# Task 1: Create a 1D array containing
# your five favorite numbers.
favourite_numbers=np.array([6,9,5,8,28])

# Task 2: Create a 2D array containing  
# marks of 4 students in 3 subjects.
marks=np.array([[85,90,78],[92,88,95],[76,84,89],[90,93,87]])

# Task 3: Print the dimensions and shape
# of both arrays.
print("Favorite Numbers:")
print(favourite_numbers.ndim)
print(favourite_numbers.shape)
print("\nMarks:")
print(marks.ndim)
print(marks.shape)

# Task 4: Create an array containing
# numbers from 1 to 20.
numbers_1_to_20=np.arange(1,21)

# Task 5: Create an array of 10 zeros.
zeros_array=np.zeros(10)

# Task 6: Calculate the average marks
# of the 2D student array.
average_marks=np.mean(marks)
# Task 7: Find the highest mark.
highest_mark=np.max(marks)