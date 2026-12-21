from pydantic import BaseModel , Field , computed_field, field_validator
from typing import Annotated, Literal, Optional


class raw_data_val(BaseModel):
    
    age : Annotated[int,Field(...,gt=0,lt=100,description='Age of the customer')]
    weight: Annotated[float,Field(...,gt=0,description='weight of the customer')]
    height: Annotated[float,Field(...,gt=0,description='height of the customer')]
    income_lpa: Annotated[float,Field(...,gt=0,description='income of the customer in lpa')]
    smoker: Annotated[bool,Field(...,description='is a smoker?')]
    city : Annotated[str,Field(...,min_length=3,max_length=20,description='city of the customer')]
    occupation : Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'],Field(...,min_length=5,max_length=100,description='job of the customer')]
    
    @field_validator('city')
    @classmethod
    def normalize_city(cls,v:str)->str:
        v = v.strip().title()
        return v