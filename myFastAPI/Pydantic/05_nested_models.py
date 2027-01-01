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
    gender: str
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
    "gender": "Male",
    "address": address1
}

patient1 = Patients(**patient1_info)

# print(patient1)
print(patient1.name)
print(patient1.address.city)
print(patient1.address.pincode)