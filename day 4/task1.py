
# create a enrollment class with instance attributes and methods
#name and date of birth as instance attributes
#create methods to display the details of the enrollment

class Enrollment:
    Name = ""
    DateOfBirth = ""

#without __init__ method, we can directly assign values to instance attributes

enrollment1 = Enrollment()
enrollment1.Name = "Leo"
enrollment1.DateOfBirth = "2000-01-01"

enrollment2 = Enrollment()
enrollment2.Name = "Anu"
enrollment2.DateOfBirth = "1995-05-15"

print("Name:", enrollment1.Name)
print("Date of Birth:", enrollment1.DateOfBirth)

print("Name:", enrollment2.Name)
print("Date of Birth:", enrollment2.DateOfBirth)


#add attribute blood group as dynamic attribute to an existing class 
enrollment1.BloodGroup = "A+"
enrollment2.BloodGroup = "B-"

print("Name:", enrollment1.Name)
print("Date of Birth:", enrollment1.DateOfBirth)
print("Blood Group:", enrollment1.BloodGroup)

print("Name:", enrollment2.Name)
print("Date of Birth:", enrollment2.DateOfBirth)
print("Blood Group:", enrollment2.BloodGroup)

#method using self,display method to display details
def display_details(self):
    print("Name:", self.Name)
    print("Date of Birth:", self.DateOfBirth)
    if hasattr(self, "BloodGroup"):
        print("Blood Group:", self.BloodGroup)

Enrollment.display_details = display_details

enrollment1.display_details()
enrollment2.display_details()

#self refers to the instance of the class that is calling the method. It allows access to instance attributes and other methods within the class.