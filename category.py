import json 
def get_category():
    with open("category.json" , "r") as f:
        data = json.load(f)
    return data

# st4t

