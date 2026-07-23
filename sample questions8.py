# 1) Create a dictionary with keys: 'brand', 'model', 'year'. Print each value.


car_details = {'brand':'kia','model': 'seltos' , 'year': 2015}

print(car_details.get ('brand'))
print(car_details.get ('model'))
print(car_details.get ('year'))

# 2) Add a new key 'color' to the dictionary and update the value of 'year'.

car_details ['color']= 'black'

car_details ['year']=2025
print(car_details)


# 3) Delete the key 'model' and print the updated dictionary.


del car_details ['model']
print (car_details)

# 4) Use get() to access a key that doesn't exist. Provide a default value.



# 5) Create a nested dictionary for 2 students and print the grade of the second student.

students = { '01': {'name':'swapnil','grade':'B'},
            '02':{'name':'kavy','grade':'A'}
            }
print(students['02']['grade'])

# 6) Loop through a dictionary and print all keys and values line by line.

# 7) Use pop() to remove an element and print the remaining dictionary.

print (car_details.pop('brand'))
print(car_details)

# 8) Create a dictionary from two lists: one of keys and one of values.