

#writing a file
# st ='hey harry you are a good boy '

# f= open("myfile.txt","w")
# f.write(st)
# f.close()

#reading a file
# f= open("file.txt")
# data=f.read()
# print(data)
# f.close()

# f=open("file.txt")
# lines=f.readlines()
# print(lines,type(lines))
# f.close()

# f=open("file.txt")
# lines=f.read()
# print(lines,type(lines))
# f.close()

# the same can be done using with statement.

with open("file.txt") as f:
    print(f.read())
    # you dont need to close the file when using with statement
    