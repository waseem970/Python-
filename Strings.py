#ways to create strings in python
# name='waseem'
# name1='waseem'
# name2='''waseem'''


#slicing in strings
# name3=name[0:4]
# print(name3)

# a='mohammed'
# b=a[0]
# print(b)


#negative slicing

# name4 ='waseem'             


                            
# print(name4[-4:-1])

# w a s e e m
# -6 -5 -4  -3  -2 -1

#name='waseemkhan'
#print(name[:4]) #wase
#print(name[4:]) #emkhan
#print(name[::2]) #wsemka

#slicing with skip value

# a='0123456789'
# print(a[1:7:2]) 
# print(a[1:7])


#functions in strings

name="waseem  khan"
print(len(name))
print(name.endswith('k'))
print(name.startswith('w'))
print(name.capitalize())
print(name.find('k'))
print(name.replace('khan','k'))
print(name.count('a'))
print(name.lower())
print(name.upper())
