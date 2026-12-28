# def insert_patient_data(name,age):

#     print(name)
#     print(age)

#     print("inserted patient data")

# insert_patient_data("harsh","twenty-three") # -> NO TYPE VALIDATION PRESENT

# Using Type Hint this time
# def insert_patient_data(name: str,age: int): 

#     print(name)
#     print(age)

#     print("inserted patient data")

# insert_patient_data("harsh",23) #Type Hint present but still any type can be sent ("harsh","thirty")->
# insert_patient_data("harsh","thirty") # will run this too without any error -> Type hint is only for informing dev but not so strong in prod level code to use 

# Using this time with Strong/strictly Enforced type rule(MANUAL TYPE VALIDATION)
# def insert_patient_data(name: str,age: int): 
#     if type(name) == str and type(age) == int:
#         if age < 0: 
#             raise ValueError("Age can't be negative") # performing DATA VALIDATION too
#         else:
#             print(f"name: {name}")
#             print(f"age: {age}")
#             print("inserted patient data")
#     else:
#         raise TypeError('Incorrect Data Type')

# insert_patient_data("harsh",0)

# but this is manual validation logic can not scalable for the other funtions (insert data / update data / retrieve data) so we need Pydantic validation for python

