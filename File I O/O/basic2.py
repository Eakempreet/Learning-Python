# if we do not need to close the file everytime
# what we can do is

# with open(r'D:\Eakem\Learning Python\File I\O\test.txt') as my_file:
#     print(my_file.readlines()) # here r means raw


# # default mode = r = read
# with open(r'D:\Eakem\Learning Python\File I\O\test.txt' , mode = 'r') as my_file:
#     print(my_file.readlines())

# writing = w
# read and write = r+
# with open(r"D:\Eakem\Learning Python\File I\O\test.txt", mode="r+") as my_file:
#     text = my_file.write(":)")  # overwite the current text as cursor reset to 0
#     print(text)  # number of charaters


# append = a
# put charaters at the end of the file text

# with open(r"D:\Eakem\Learning Python\File I\O\test.txt", mode="a") as my_file:
#     text = my_file.write(" :)")
#     print(text)

# write = w , will remomve all the content and write this
# with open(r"D:\Eakem\Learning Python\File I\O\test.txt", mode="w") as my_file:
#     text = my_file.write(" :)")
#     print(text)

with open(r"sad.text", mode="w") as my_file:
    text = my_file.write(":(")
    print(text)
# creates the new file sad.text in the learning python folder
