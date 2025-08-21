name=input("enter your name: ")
notes=input("enter your notes: ")

with open("notes.txt", "w") as f:
    f.write("name: " + name + "\n" + "notes: " + notes)

with open("notes.txt", "r") as f:
    print(f.read())    