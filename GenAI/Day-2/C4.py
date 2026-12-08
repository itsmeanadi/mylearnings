data = [
    {"name": "Aman", "age": 20},
    {"name": "Riya", "age": 17},
    {"name": "Sam", "age": 22},
    {"name": "Raj", "age": 16}
]

for i in data:
    if i["age"] > 18:
        print(i["name"])

result=[
    person["name"]
    for person in data if person["age"]>18
]
print(result)
