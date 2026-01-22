# will only work if the terminal is in Learning Python directory

# ./ -> from current folder to the existing folder
# lets say we are in File I/O
# ./app/test.txt
# ../ -> goes back to the folder
# if /File i\o/apps/ text.txt
# then ../apps means going back to File i\o

with open(r"File I\O/test.txt", mode="w") as my_file:
    text = my_file.write("Heloooo")
    print(text)
