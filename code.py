from pathlib import Path
import os



def create():
    try:
        name = input("enter the name of the file to create :- ")
        path = Path(name)
        if not Path.exists(path):
            with open(path,"w") as f:
                data = input(f"type anything to add in the {path} :- ")
                f.write(data)
            print(f"file {path} created successfully ")
        else:
            print("The file already exists.")
    except Exception as err:
        print(f"error occurred as {err}")


def read():
    pass


def update():
    pass


def delete():
    pass


print("welcome to file handling ")
print("press '1' to create a file ")
print("press '2' to read the file ")
print("press '3' to update the file ")
print("press '4' to delete the file ")

choice = int(input("enter your choice :- "))
if choice == 1:
    create()