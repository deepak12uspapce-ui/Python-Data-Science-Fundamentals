
# NumPy and Pandas

# Create NumPy Array
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print("NumPy Array:", numbers)
print("First Element:", numbers[0])
print("Last Element:", numbers[-1])


# Sum and Average using NumPy
marks = np.array([80, 90, 75, 85, 95])

total = np.sum(marks)
average = np.mean(marks)

print("Student Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)


# Create a Pandas Series
import pandas as pd

data = [10, 20, 30, 40, 50]
series = pd.Series(data)

print("Pandas Series:")
print(series)


# Create Pandas DataFrame
data = {
    "Name": ["Arun", "Bala", "Divya", "Kumar"],
    "Age": [20, 21, 20, 22],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

print("Student Details:")
print(df)

print("Student Name:")
print(df["Name"])

print("Student Age:")
print(df["Age"])

print("Student Marks:")
print(df["Marks"])


# 5. Calculate Average Student Marks
data = {
    "Name": ["Arun", "Bala", "Divya", "Kumar"],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

average = df["Marks"].mean()

print("Student Marks:")
print(df)

print("\nAverage Marks:", average)
