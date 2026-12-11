class Enrollment:
  emp_name = ''
  emp_DOB = ''
  emp_Bgroup = ''
  def initialization(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} ')
    print(f'Blood Group:{self.emp_Bgroup}')

e1=Enrollment()
e1.initialization('Anu','1995-05-15','B-')
e1.display()

e2=Enrollment()
e2.initialization('Leo','2000-01-01','A+')
e2.display()

