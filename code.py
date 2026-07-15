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
    try:
        name = input("enter the file name to read :- ")
        path = Path(name)
        if Path(path).exists:
            with open(path,"r") as f:
                data2 = f.read()
                print(f"the content of the file is \n {data2}")
        else:
            print(f"no file named {path}.")
    except Exception as err:
        print(f"error occurred as {err}")

    


def update():
    try:
        name = input("enter the file name to update :- ")
        path = Path(name)
        if Path(name).exists:
            print("press '1' to change the name of the file")
            print("press '2' to append ")
            print("press '3' to overwrite ")
            a = int(input("enter your choice :- "))
            if a == 1:
                newname = input("enter the new name:- ")
                new_path = Path(newname)
                if  not new_path.exists():
                    path.rename(new_path)
                    print(f"the file named {name} to {newname} ")
                    
                    
                else:
                    print("file name already exists")
                    
            elif a == 2:
                data = input("type to append :- ")
                with open(path,"a") as f:
                    f.write("\n " +  data)
                print("appended successfully ")
            elif a == 3:
                
                data = input("type to overwrie :- ")
                with open(path,"a") as f:
                    f.write( data)
                print("overwrited successfully")    
            else:
                print("error")

        else:
            print("no file exists")
    except Exception as err:
        print(f"error occurred as {err}")



def delete():
    try:
        name = input("enter the file name to delete :- ")
        path = Path(name)
        if Path(path).exists:
            Path.unlink(path)
            print(f"file {name} deleted successfully")
    except Exception as err:
        print(f"error occurred as{err}")

print("welcome to file handling ")
print("press '1' to create a file ")
print("press '2' to read the file ")
print("press '3' to update the file ")
print("press '4' to delete the file ")

choice = int(input("enter your choice :- "))
if choice == 1:
    create()

elif choice == 2:
    read()

elif choice == 3:
    update()

elif choice == 4:
    delete()