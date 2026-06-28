#List comprehension
list1=[1,2,3,4,5]
list1.append(10)
#print(list1) #output:[1, 2, 3, 4, 5, 10]
list1[1]=6
print(list1) #output:[1, 6, 3, 4, 5, 10]

#Tuple
tuple1=(1,2,3,4,5,6)
#tuple1[1]=10
print(tuple1) #output:TypeError: 'tuple' object does not support item assignment

#Slicing
print(list1[::-1])#output: [10, 5, 4, 3, 6, 1]
print(list1[2:])#output: [3, 4, 5, 10]
print(list1[:4])#output: [1, 6, 3, 4]
print(list1[2:5])#output: [3, 4, 5]