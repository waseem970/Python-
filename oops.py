# class Employee:
#     company='vm'

#     def get_salary(self):
#         print(self)
#         return 32000
    

# e=Employee()
# print(e.get_salary())

# e1=Employee()
# print(e1.get_salary())
# print(e1.company)




class Employee:

    company="optum"  #this is a class attribute
    def __init__(self, salary,name,bond,company):
        self.salary=salary
        self.name=name
        self.bond=bond
        # self.company=company


    def get_salary(self):
        return self.salary
    
    def get_info(self):
        print(f"The name of employee is {self.name}. his salary is {self.salary}. The bond is {self.bond}. company name {self.company}")

e1= Employee(34000,"John Doe",4,"tesla")
# print(e1.get_salary())
# e1.get_info()
print(e1.company)  # will always print instance attribute wherever present


#inheritance 





        
