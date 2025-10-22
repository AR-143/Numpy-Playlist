import numpy as np

#Input marks (rows = students, columns = subjects)
# Suppose we have 4 students and 3 subjects: Math, Science, English
marks = np.array([
    [85,78,92],
    [76,85,83],
    [89,90,94],
    [70,65,80],
])

#Calculate average, highest, and lowest marks for each student
average_marks = np.mean(marks, axis=1) #mean row-wise 
highest_marks = np.max(marks, axis=1)
lowest_marks = np.min(marks, axis=1)

#Subject-wise toppers
# Axis = 0 means column-wise (i.e. each subject)
print(f"Average marks of each student: {average_marks}")
print(f"Highest marks of each student: {highest_marks}")
print(f"Lowest marks of each student: {lowest_marks}")

subject_toppers = np.argmax(marks, axis=0)
subjects = ["Maths","Science","English"]

print("\nSubject-wise toppers")
for i,subject in enumerate(subjects):
    print(f"{subject} topper: Subject {subject_toppers[i]+1} with marks {marks[subject_toppers[i],i]}")

#Overall statistics
print("\nOverall average marks:", np.mean(marks))
print("Overall highest marks:", np.max(marks))
print("Overall lowest marks:", np.min(marks))