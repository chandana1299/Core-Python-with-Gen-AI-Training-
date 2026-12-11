#File handling
#  |-> used to read/write files
#  |-> provides various methods to manipulate files like open, read, write, close, etc.
#  |-> supports different file modes like 'r', 'w', 'a', 'rb', 'wb', etc.
#  |-> ensures proper resource management using context managers (with statement)

#----------------------------------------------------------
# Keyboard <STDIN> -<-- input()---- python ----- print()-->- Monitor(STDOUT)
#                                -------------
#                                    | read/write
#                                    |
#                                  storage(FILE)

# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# 2. Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE(need to be typecasted to string type)
# 3. Reading data from <file1> ->python ->create/write data to <file2>


#---------------------------------------------------------------
f = open(r'C:\Users\Admin\Documents\training\day 3\emp.csv', 'r')

print(f.read())
print(f.readline())
f.close()

fobj = open(r'C:\Users\Admin\Documents\training\day 3\emp.csv','r')
L = fobj.readlines()

for var in L:
  print(var.strip())

print(L[-3:]) # last 3 lines


app = 'flask-CRM'
version = 1.0
port = 5001
debugMode = True
wobj = open('r1.log','w')
wobj.write('Data-1\n')
wobj.write(f'App {app} version is:{version}\n')
wobj.write(f'{app} running port number:{port}\n')
wobj.write(f'{app} mode is {debugMode}\n')
wobj.write('-'*25)
wobj.close()
with open('r1.log','r') as robj:
    print(robj.read())



3. #Reading data from <file1> ->python ->create/write data to file2
# --------------------------------------------------------------------


fobj = open('r1.log','r')


wobj = open('ResultFile','w')


s = fobj.read() # reading from InputFile
wobj.write(s)   # writing to ResultFile


fobj.close()
wobj.close()
print(s)




