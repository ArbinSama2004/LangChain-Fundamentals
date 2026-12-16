"""
Simple example use case of pydantic where we validate student name is string or not
"""

from pydantic import BaseModel
from typing import Optional

class Student(BaseModel):
    
    name: str = 'John Doe' # set the default value
    age: Optional[int] = None # Use of Optional, If user doesn't share the age, and set to None if not shared
    
new_student = {'name':'Sama'}
student = Student(**new_student) 
print(student)
print(type(student)) # here student is a pydantic object

# convert pydantic object into python dict
print('='*193)
print('Converted to dictionary')
student_dict = dict(student)
print('Name:', student_dict['name'])

# convert pydantic object into json
print('='*193)
print('Converted to json')
student_json = student.model_dump_json()
print('Json:', student_json)