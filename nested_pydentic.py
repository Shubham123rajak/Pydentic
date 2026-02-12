from pydantic import BaseModel


class Address(BaseModel):

    city: str
    state: str
    pincode: str

class Athelete(BaseModel):

    name:str
    age: int
    address : Address

def printer(athelete : Athelete):
    print(athelete.name)
    print(athelete.address)    

Add = {'city': 'Noida','state' : 'UP', 'pincode':'222302'}
Address1 = Address(**Add)
athelete = {'name' : 'Suraj','age' : 30,'address':Address1}
athelete1 = Athelete(**athelete)        


# temp = athelete1.model_dump(
#     include={
#         'name':'name',
#         'age':'age',
#         'address': {'pincode'}
#     }
# )
temp = athelete1.model_dump(
    include={
        'name': True,
        'age': True,
        'address': {
            'pincode': True
        }
    }
)

temp1 = athelete1.model_dump_json()
print(temp)
print(type(temp))
print(temp1)
print(type(temp1))

printer(athelete1)