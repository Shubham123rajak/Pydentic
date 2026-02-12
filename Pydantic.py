from pydantic import BaseModel,EmailStr,AnyUrl,Field,model_validator,field_validator,computed_field
from typing import Optional,List,Annotated
from typing_extensions import Self

class Athelete(BaseModel):
    name : Annotated[str, Field(max_length=50,title='Name of the athelete', 
                                description='Name of the person should be in greater then 50', examples=[])] 
    age : int  = Field(gt = 0,lt=120)
    weight : Annotated[int,Field(gt=0, strict=True)]
    height : Annotated[int, Field(gt = 0, description='Provie height must be in cm')]
    email : EmailStr
    address : Optional[str] = None
    events : Annotated[Optional[List[str]], Field(default='3km_For_Fun')]
    maried : Optional[bool] = False
    profile : AnyUrl
    contect_detail : dict[str,str]

    @computed_field
    @property
    def bmi(self) ->float:
        bmi = (self.weight*10000/(self.height*self.height))
        return bmi

    @model_validator(mode = 'after')
    def validate_emergency_detail(self) -> Self :

        if self.age <5 and 'emergency' not in self.contect_detail:
            raise ValueError('if age of Athelete less then 5 then emergency contect detail should be there')
        
        else:
            return self
        
    @field_validator('email',mode='after')
    @classmethod
    def validate_email(cls,value):
        valid_domain = ['hcltech.com','ikea.com','ingka.com']
        valid_email = value.split('@')[-1]
        if valid_email not in valid_domain:
            raise ValueError('Please enter valid detail')
        else:
            return value    

    @field_validator('name', mode = 'after')
    @classmethod
    def transform_name(cls, value):
        return value.upper()



def event_sport(athelete : Athelete):
    print(athelete.name)
    print(athelete.age)
    print(athelete.events)
    print(athelete.maried)
    print(athelete.contect_detail)
    print(athelete.weight)
    print(athelete.height)
    print(athelete.bmi)

detail = {'name' : 'Ronak', 
          'age': 4,
          'weight' : 50,
          'height' : 163,
          'email' : 'ronak@hcltech.com',
          'address':'deharadhun',
          'events':['Running'],
          'profile' : 'https://docs.pydantic.dev/latest/concepts/models/',
          'contect_detail' : {'emergency' : '93451256'}
          }

athelete1 = Athelete(**detail)

event_sport(athelete1)

