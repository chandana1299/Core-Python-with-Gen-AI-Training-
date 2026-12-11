#---------------------------------
# Tuple - Collection of different types of value - index - immutable - ()

print(type([]),type(()))

# Tuple example
t = (1, 'hello', 3.14, True)
print(t)
print(t[0])
print(t[-1])

# Tuple is immutable
# t[0] = 100 # This will raise an error
 
 # Multiple initialization
# -------------------------
# variable1,variable2,variable3,...Vn = Value1,value2,value3..Vn

v1,v2,v3 = 100,'demo1','4KM'
print("v1=", v1)
print("v2=", v2)
print("v3=", v3)

#----------------------------------------------
emp_info = ['Raj','sales','pune',1000]
ename,edept,eplace,ecost = emp_info
print("ename=", ename)
print("edept=", edept)
print("eplace=", eplace)
print("ecost=", ecost)


# split() - split single data ->multiple values//list

s = '101,raj,sales,pune,1000'
print(type(s),len(s))

s.split(',')
L = s.split(',')
eid,ename,edept,eplace,ecost = s.split(",")

print(f'Emp name is:{ename} working dept is:{edept}')
tax = int(ecost) * 0.18
gs = tax + int(ecost)
print(tax)
print(gs)

L=['Demo1','root','8th Dec 2026']
# "".join(inputList) ->str

",".join(L)
print(",".join(L))
