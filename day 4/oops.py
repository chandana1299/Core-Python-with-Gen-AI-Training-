
# Object Oriented Programming 
#-------------------------------

#class,object,methods,attributes,inheritance,polymorphism,encapsulation,abstraction
#class-type
## python user defined class is mutable
#                             ---------
# using className - we can access class attributes
# using object - we can access instance attributes

class product:
  pid = 101
  pcost = 990.32
  pstatus = True

print(type(product))
print(type(int),type(float),type(list),type(bool))

# creating object of class product
p1 = product()
print(p1.pid, p1.pcost, p1.pstatus)

# accessing class attributes using class name
print(product.pid, product.pcost, product.pstatus)

# adding instance attributes
p1.pname = "Laptop"
p1.pbrand = "Dell"
print(p1.pid, p1.pcost, p1.pstatus, p1.pname, p1.pbrand)

# accessing instance attributes using object
print(p1.pname, p1.pbrand)

# accessing class attributes using object
print(p1.pid, p1.pcost, p1.pstatus)

# adding another object of class product
p2 = product()
p2.pname = "Smartphone"
p2.pbrand = "Samsung"
print(p2.pid, p2.pcost, p2.pstatus, p2.pname, p2.pbrand)

# accessing instance attributes of p2 using object
print(p2.pname, p2.pbrand)



