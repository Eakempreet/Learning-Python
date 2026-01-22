'''

file i/o

File I/O (Input/Output) 
in Python refers to reading
from and writing to 
files. Python provides
built-in functions and
methods to handle file
operations efficiently.
'''

my_file = open(r'D:\Eakem\Learning Python\File I\O\test.txt'
               )
# print(my_file)  # gives the file object

# print(my_file.read()) # read all the file
# # print(my_file.read()) # read all the file  # has the idea of cursor so nothing prints as it goes to  the end so thats why we use the seek
# my_file.seek(0) # brings the cursor to the 0th index

# print(my_file.read()) # read all the file


# print(my_file.readline()) # reads only single line
# print(my_file.readline()) 
# print(my_file.readline()) 


print(my_file.readlines()) # gives the list of all the lines

my_file.close() # close the file