
#task 4
class Enrollment:
  def __init__(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')

obj1 = Enrollment('Arun','1st Jan','A+')
obj1.display()

obj2 = Enrollment('Lea','2nd Feb','B-')
obj2.display()




