#Scope- Demonstrating global variable usage across functions
#global scope can be defined inside a function using the 'global' keyword
#variables defined with 'global' inside a function can be accessed across other functions
#----------------------------------------------------------------------------------------------
# Example: Defining global variables inside f1 and accessing them in f2 and f3
def f1():
  global app,port
  app = 'fastApi'
  port = 8000

def f2():
  print('From f2 block:')
  print(f'App name {app} port:{port}')

def f3():
  print(f'running port number:{port}')
2
f1()
f2()
f3()