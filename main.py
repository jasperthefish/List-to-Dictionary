# Write a program to create a list with 5 students details (role number, name, grade). 
# Then convert that list into a dictionary.

list1 = [["Simon", 12], ["Maria", 9], ["Stella", 12], ["Raven", 8], ["Veronica", 3]]
dictionary = {}


for i in range(len(list1)):
    dictionary[i] = list1[i]

print(dictionary)