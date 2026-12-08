students = {
    "Aman": 85,
    "Raj": -5,
    "Riya": 92,
    "Neha": None,
    "Karan": 110,
    "Dev": 65
}

results = {name:score
           for name, score in students.items()
           if score is not None and score >= 75
           }
li= [ n for n in students.values() if n is not None and n >= 0]
print(li)
print(results)     