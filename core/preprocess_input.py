import pandas as pd
from config.city_tier import tier_2_cities,tier_1_cities
def process_data(data):
    df = pd.DataFrame([data.model_dump()])

    df['bmi']=df["weight"] / (df["height"] ** 2)

    def age_group(age):
        if age < 25:
            return "young"
        elif age < 45:
            return "adult"
        elif age < 60:
            return "middle_aged"
        return "senior"

    df['age_group']=df['age'].apply(age_group)

    def lifestyle_risk(row):
        smoker = row["smoker"] == True
        if smoker and row["bmi"] > 30:
            return "high"
        elif smoker or row["bmi"] > 27:
            return "medium"
        else:
            return "low"

    df['lifestyle_risk']=df.apply(lifestyle_risk,axis=1)

    

    def city_tier(city):
        if city in tier_1_cities:
            return 1
        elif city in tier_2_cities:
            return 2
        else:
            return 3
    df['city_tier'] = df['city'].apply(city_tier)

    df = df.drop(columns=['age', 'weight', 'height', 'smoker', 'city'])

    return df