
# Python File Handling

#Create and write a file
file = open("student.txt", "w")

file.write("Student Name: Arun\n")
file.write("Age: 20\n")
file.write("Marks: 85\n")

file.close()

print("File created and data written successfully!")


#Read the file
file = open("student.txt", "r")

print("\nFile Content:")
print(file.read())

file.close()


#Append new data
file = open("student.txt", "a")

file.write("Course: Python\n")

file.close()

print("New data added successfully!")


# 4. Read updated file
file = open("student.txt", "r")

print("\nUpdated File Content:")
print(file.read())

file.close()
