from pathlib import Path
import os

def readFileAndFolder():
    path = Path(".")
    files = list(path.rglob("*"))
    for i,items in enumerate(files):
        print(f" {i+1} : {items}")


def createFile():
    try:
        readFileAndFolder()
        input_name = input("Enter the name of file that you want to create = ")
        path = Path(input_name)

        if path.exists():
            print(f"file with name '{path}' is already exists. ")
            return
        with open(path,"w") as fs:
            data = input("Enter the data that you want to add in file :- ")
            fs.write(data)

            print("File created Succesfully.")
    except Exception as err:
        print(f"An error occured as {err}")


def readFile():
    try:
        readFileAndFolder()
        input_name = input("Enter the name of file that you want to read = ")
        path = Path(input_name)
        if not path.exists():
            print(f"file with name '{path}' is not exists. ")
            return
        with open(path,"r") as fs:
            data = fs.read()
            print(data)
    except Exception as err:
        print(f"An error occured as {err}")


def updateFile():
    try:
        readFileAndFolder()
        input_name = input("Enter the name of file that you want to update = ")
        path = Path(input_name)
        if not path.exists():
            print(f"file with name '{path}' is not exists. ")
            return

        print(f"press 1 for updating a file name from this {path}.")
        print(f"press 2 for overwrite a {path}.")
        print(f"press 3 for adding new data in a {path}.")
        print("----------------------------------------------------------------------------")
        print("")
        user_option = input(f"Enter your option that you want to do with {path} = ")
        if user_option == "1":
            new_file_name = input("Enter new file name = ")
            path2 = Path(new_file_name)
            path.rename(path2)
            print(f"file name changed succesfully from {path} to {path2}.")
        elif user_option == "2":
            with open(path,"w") as fs:
                data = input(f"Enter the data that you want to add in file {path}:- ")
                fs.write(data)
                print("data overwrite succesfully.")
        elif user_option == "3":
            with open(path,"a") as fs:
                data = input(f"Enter the data that you want to add in file {path}:- ")
                fs.write(" " + data)
                print("data append succesfully.")
        else:
            print("You choose wrong option.")

    except Exception as err:
        print(f"An error occured as {err}")


def deleteFile():
    try:
        readFileAndFolder()
        input_name = input("Enter the name of file that you want to delete = ")
        path = Path(input_name)
        if not path.exists():
            print(f"file with name '{path}' is not exists. ")
            return
        os.remove(path)
        print(f"file remove succesfully.")
    except Exception as err:
        print(f"An error occured as {err}")


while True:
    print("press 1 for creating a file.")
    print("press 2 for reading a file.")
    print("press 3 for updating a file.")
    print("press 4 for deleting a file.")
    print("press q for Quit.")
    print("----------------------------------------------------------------------------")

    user_input = input("What you want to do with file Enter no between 1 to 4 = ")
    print("")

    if user_input=="1":
        #create a file.
        createFile()

    elif user_input=="2":
        #read a file.
        readFile()
    
    elif user_input=="3":
        #update a file.
        updateFile()
    
    elif user_input=="4":
        #delete a file.
        deleteFile()

    elif user_input.lower() == "q":
        print("Thank you from anuska side (akshat bhabi)!")
        break

    else:
        print("chosse right option.")
    print("----------------------------------------------------------------------------")
    
