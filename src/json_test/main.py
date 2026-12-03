import json
import pandas as pd

def extract(raw_data):
    students_data = pd.DataFrame(raw_data['students'])
    gender_data = pd.DataFrame(raw_data['gender'])
    cars_data = pd.DataFrame(raw_data['cars'])
    rgbCode_data = pd.DataFrame(raw_data['rgbCode'])
    countries_data = pd.DataFrame(raw_data['countries'])
    return students_data, gender_data, cars_data, rgbCode_data, countries_data

def transform(students_data, gender_data, cars_data, rgbCode_data, countries_data):
    """Transform the extracted data into a expected format."""
    gender_data = gender_data.rename(columns={"label" : "gender"})
    df = students_data.merge(gender_data, on="gender_id", how="left").drop(columns=["gender_id"])
    
    cars_data = cars_data.set_index('car_id')
    df["adore_car"] = df["adore_car"].map(
        lambda x: {"car_brand": cars_data.loc[x, "car_brand"], 
                   "brand_from": cars_data.loc[x, "car_make"]})
    
    brand = cars_data["car_brand"]
    df["car_brand"] = df["car_brand"].map(lambda x: [brand[i] for i in x])
    
    c = countries_data.explode("user_ids")
    c["user_ids"] = c["user_ids"].map(lambda x: int(x["userId"]))
    c = c[["user_ids", "label"]].rename(columns={"user_ids": "user_id", "label": "countries"})
    df = df.merge(c, on="user_id", how="left")
    
    rgb = {r["label"]: r for r in rgbCode_data.to_dict("records")}
    df["colors"] = df["color"].map(lambda names: [rgb[i] for i in names])
    df = df.drop(columns=["color"])
    
    df = df[["user_id","first_name","last_name","gender","adore_car","car_brand","countries","colors"]]    
    result = df.to_dict("records")
    return result

def load(transformed_data):
    """Load the transformed data into a JSON file."""
    with open('data/output.json', 'w') as file:
        json.dump(transformed_data, file, indent=4)

def validate(transformed_data):
    """Validate the transformed data."""
    with open('data/answer.json', 'r') as file:
        answer_data = json.load(file)
    return transformed_data[0] == answer_data[0]    

def main():
    with open('data/input.json', 'r') as file:
        raw_data = json.load(file)
    students_data, gender_data, cars_data, rgbCode_data, countries_data = extract(raw_data)
    transformed_data = transform(students_data, gender_data, cars_data, rgbCode_data, countries_data)
    if validate(transformed_data):
        print("Validation successful: Transformed data matches the expected answer.")
        load(transformed_data)

if __name__ == "__main__":
    main()