from pydantic import BaseModel

class UserHealthInput(BaseModel):
    age: int
    gender: str
    blood_group: str
    disease: str
    language: str  # "en" or "hi"
