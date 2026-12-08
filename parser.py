import json
from models import Equipment

def load_equipment(filename):
    with open(filename, "r", encoding="utf-8") as file:
        items=json.load(file)

        result=[]
        for item in items:
            result.append(Equipment(**item))
        return result