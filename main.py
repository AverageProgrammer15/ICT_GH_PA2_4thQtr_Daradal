from pyscript import display, document

class Dog():
    def __init__(self, breed, age, name, owner):
        self.breed = breed
        self.age = age
        self.name = name
        self.owner = owner
    
    def bark(self):
        display(f"{'arf~' * 5}", target="output")
    

class Dog_Subclass(Dog):
    pass


def create_dogclass(e):
    breed = document.getElementById("breed").value
    age = document.getElementById("age").value
    name = document.getElementById("dog_name").value
    owner = document.getElementById("owner").value

    new_class = Dog_Subclass(breed, age, name, owner)

    document.getElementById("output").innerHTML = ""
    
    class_dict = new_class.__dict__

    for key, value in class_dict.items():
        display(f"{key.title()}: {value}",target="output")