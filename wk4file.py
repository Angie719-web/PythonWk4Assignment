file = open('Week4Assignment.txt', 'w')
content ='File Handling and Exception Handling\n'
file.write("This is my first Python text file\n")
file.write("Python is interesting\n")
file.write("Am learning alot from this course\n")
file = open('Week4Assignment.txt','r')
print(file.read())

try:
    file = open('Week4Assignment','r')
    content = file.read()
    print(content)
except FileNotFoundError:
   print("The file does not exist. Kindly check the file name and try again.")


