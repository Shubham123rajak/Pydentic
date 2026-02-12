def event_sport(name: str, age: int):
    if(type(name) == str and type(age) == int):
        if(age > 0):
            print(name)
            print(age)
        else:
            raise TypeError("age should be greater then 0")
    else:
        raise TypeError("age should be number")

event_sport('Rahul', '50')