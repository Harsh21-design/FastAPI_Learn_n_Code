from pydantic import BaseModel

class Address(BaseModel):
    house_number: int
    street: str
    city: str
    state: str
    pincode: int

class Patients(BaseModel):
    name: str
    age: int
    gender: str = "Male" #only for example of exclude_unset=true (below)
    address: Address

address_dict = {
    "house_number": 66,
    "street": "kailashpuri colony MR10",
    "city": "Indore",
    "state": "M.P",
    "pincode": 452010
}

address1 = Address(**address_dict)

patient1_info = {
    "name": "harsh",
    "age": 23,
    # "gender": "Male",
    "address": address1
}

patient1 = Patients(**patient1_info)

## SERIALIZATION

# when we need to use pydantic models as python dict or json
# we use model.dump() or model.dump.json() 
# then extract the formate

# temp = patient1.model_dump()

# print(temp)
# print(type(temp))


# control what to export in formates:

# when require only specific one or more than one model item
# use parameter include=['']
# temp1 = patient1.model_dump(include=['age','gender'])
# print(temp1)
# print(type(temp1))

# when you require to exclude specific one or more than one model item
# use parameter exclude=['']
# temp2 = patient1.model_dump(exclude=['name','age'])
# temp2 = patient1.model_dump(exclude={'address':['state']})
# print(temp2)
# print(type(temp2))

# one more exclude_unset=True (uses when the time of object creation & excluding particular field that wat not set up)
# for example gender was not set in patient dict
temp3 = patient1.model_dump(exclude_unset=True)
print(temp3)
