import numpy as np 

numbers=np.array([10,20,30,40,50])

print(np.zeros(5)) #create an array of zeros
print(np.ones(5)) #create an array of ones
print(np.arange(5)) #create an array of numbers from 0 to 4
print(np.linspace(0,1,5)) #create an array of 5 numbers from 0 to 1

numbers=np.array([10,20,30,40,50])

print(np.sum(numbers)) #sum of all elements in the array
print(np.mean(numbers)) #mean of all elements in the array  
print(np.std(numbers)) #standard deviation of all elements in the array
print(np.max(numbers)) #maximum element in the array
print(np.min(numbers)) #minimum element in the array