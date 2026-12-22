import numpy as np

# Student marks: 5 students, 3 subjects

marks = np.array([
    [85, 90, 78],
    [70, 65, 80],
    [95, 92, 98],
    [60, 75, 70],
    [88, 85, 90]
])

# 1. Calculate total marks of each student
print("Total marks of students",np.sum(marks,axis=1))
# 2. Calculate average marks of each student
print("average marks of studnets",np.mean(marks,axis=1))

# 3. Calculate average marks of each subject
print("average marks of each subject",np.mean(marks,axis=0))

# 4. Find the highest individual mark
print("highet individual marks",np.max(marks))
# 5. Find students with average marks above 80
print("studnets with average marks above 80",marks[np.mean(marks,axis=1)>80])

# 6. Calculate the standard deviation
print("standard deviation",np.std(marks))
# 7. Generate 5 random marks between 1 and 100
print("random marks",np.random.randint(1,100,size=5))

# 8. Find the median marks of the complete dataset
print("median marks of complete dataset",np.median(marks))
# 9. Find the student with the highest average
print("student with the highest average",np.argmax(np.mean(marks,axis=1)))

# 10. Identify all marks greater than 90
print("marks greater than 90",marks[marks>90])