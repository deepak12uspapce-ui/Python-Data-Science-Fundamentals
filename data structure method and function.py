#method and function of data structure
#list
print("List method and function")
fruit=["apple","orange","mango","banana"]
print(fruit)
fruit.pop()
print(fruit)
fruit.append("govua")
print(fruit)
num=[20,64,46,87,54,678]
print(num)
print("lenght of list:",len(num))
print("maximum:",max(num))
print("minmum:",min(num))
print("sum:",sum(num))

print("Tuple function")
tuple=(1,2,3,4,5,)
print("maximum:",max(tuple))
print("length of tuple:",len(tuple))
print("minimum:",min(tuple))
print("sum:",sum(tuple))

print("Dictionary method and function")
dictionary={"fruit":"apple","car":"ferrai","country":"India"}
print(dictionary.keys())
print(dictionary.values)
print(dictionary)
dictionary.update({"mobile":"apple"})
print(dictionary)
print("maximum:",max(dictionary))
print("minimum:",min(dictionary))
print("lenght of dictionary:",len(dictionary))

print("Set method and fucntion")
num1={13,4,4,5,3,32,34,5,5}
num2={2,4,56,4,3,4,66,778,76,54,5}
print(num1)
print(num2)
print("union")
print(num1.union(num2))
print("intersection")
print(num1.intersection(num2))
print("difference")
print(num1.difference(num2))
print("maximum:",max(num1))
print("minimum:",min(num2))

