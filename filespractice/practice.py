
#q1 create a text file notes.txt using python and write "Learning python is fun"
# with open("notes.txt","w") as f:
#     f.write("Learning python is fun")


#Q2 open notes.txt read its contetnt and print it to the console

# with open ("notes.txt", "r") as f:
#     print(f.read())


# wap that writes three lines of text to afile tasks.txt

# with open("task.txt","w") as f:
#     f.write(''' waseem study in bvrit
#             he is from cse
#             he got 4.5 lpa job
            
#             ''')

#Q3 add a line task completed

# with open("task.txt","a") as f:
#     f.write(''' 
#        task completed
            
#             ''')


#Q4 read the file and print all lines as a list using readlines()

with open("task.txt", "r") as f:
   for line in f.readlines():
      print(line)
    
    
