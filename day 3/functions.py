## Function
# ------------
# Code block - set of statements/code/instruction
# Code reusable
# 1. function definition
#  ----------------------
#  def functionName():
#       .....
# 2. function call - to invoke a definition
# Example:
# def greet():
#     print("Hello, World!")
# 
# greet()

fobj = open('C:\\Users\\Admin\\Documents\\training\\day 3\\r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('other operation-1')
fobj = open('C:\\Users\\Admin\\Documents\\training\\day 3\\r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('next operation-2')
print('End of the line')


#--------------------------------------
def file_read():
    fobj = open('C:\\Users\\Admin\\Documents\\training\\day 3\\r1.log','r')
    s1 = fobj.read()
    fobj.close()
    print(s1)

# Function call
file_read()

#--------------------------------------
def f1(fname):
  fobj = open(fname,'r')
  s = fobj.read()
  fobj.close()
  print(s)

f1('C:\\Users\\Admin\\Documents\\training\\day 3\\r1.log') # 1st call
print('other operation-1')
f1('C:\\Users\\Admin\\Documents\\training\\day 3\\r2.log') # 2nd call
f1('C:\\Users\\Admin\\Documents\\training\\day 3\\emp.csv') # 3rd call
print('Next operation-2')
print('End of the line')