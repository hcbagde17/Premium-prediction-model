from pydantic import BaseModel, Field, computed_field
from typing import Annotated,Dict

class prediction_val(BaseModel):
    predicted_category:Annotated[str,Field(...,description='predicted output category by the model',examples=["High"])]

    confidence:Annotated[float,Field(...,gt=0,lt=1,description='confidence of the predicted output category by the model',examples=[0.89])]

    class_probabilities:Annotated[Dict[str,float],Field(...,description='Output probabilities for all possible classes',examples=[{'low':0.45,'medium':0.05,'high':0.5}])]



