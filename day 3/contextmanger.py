# ContextManager
# -----------------
# with
# as
# ------//python keywords

with open('C:\\Users\\Admin\\Documents\\training\\day 3\\emp.csv','r') as fobj:
  L = fobj.readlines()
  for var in L:
    print(var.strip())



with open('r2.log','w') as wobj:
  wobj.write('data-1\n')
  wobj.write('data-2\n')
  wobj.write('data-4\n')

with open('r2.log','r') as robj:
  print(robj.read())

with open('r2.log','a') as wobj:
  wobj.write('data-4\n')

with open('r2.log','r') as robj:
  print(robj.read())


