marks ={
    "maths": 90,
    "science": 100,
    "english":80
}

print(marks, type(marks))
print(marks['maths'])
print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({'history':72})
print(marks)