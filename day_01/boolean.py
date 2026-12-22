import numpy as np

marks=np.array([50,70,60,90,45,85,88,78,95,72])

result=marks>70
print(result)

top_marks=marks[marks>70]
print(top_marks)