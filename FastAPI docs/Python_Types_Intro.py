# docs reference : (https://fastapi.tiangolo.com/python-types/) 

'''Type hints'''
# def get_name_with_age(name:str, age:int):
#     return f"{name.title()} is {age} years old."

# print(get_name_with_age("tamal", 23))

'''typing module'''

# from typing import Any

# def some_function(data: Any):
#     print(data)
    
# def processed_items(items : list[str]):
#     for item in items:
#         print(item)
        
# def processedd_items(items_t: tuple[int, int, str], items_s: set[bytes]):
#     return items_t, items_s

# def processeddd_items(prices: dict[str, float]):
#     for item_name, item_price in prices.items():
#         print(item_name)
#         print(item_price)
        
        
'''Union -> You can declare that a variable can be any of several types, for example, an int or a str'''
# def process_item(item: int | str):
#     print(item)
    
# def say_hi(name: str | None = None):
#     if name is not None:
#         print(f"Hey {name}!")
#     else:
#         print("Hello World")
        
        
'''Classes as types'''
# class Person:
#     def __init__(self,name) -> None:
#         self.name =name

# def get_person_name(one_person : Person):
#     return one_person.name

'''Pydantic -> Python library to perform data validation'''

from datetime import datetime
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str = "John Doe"
    signup_ts: datetime | None = None
    friends: list[int] = []
    
external_data = {
    "id": "123",
    "signup_ts": "2017-06-01 12:22",
    "friends": [1, "2", b"3"],
}

user = User(**external_data)
print(user)
print(user.id)


'''Type Hints with Metadata Annotations -> Python also has a feature that allows putting additional metadata in these type hints using Annotated.'''

from typing import Annotated

def say_hello(name: Annotated[str, "this is just metadata"]) -> str:
    return f"Hello {name}"