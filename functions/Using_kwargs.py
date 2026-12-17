def student(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
student(name="divya",age=21,course="python")