
#inheritance- is the property of a class to derive attributes and methods from another class (base class) to a new class (derived class)
# Inheritance
# --------------
# ISA

class product:
  pname = 'pX'

class customer:
  cname = 'cusA'

objP = product()
print(objP.pname)

# objP.cname # AttributeError: 'product' object has no attribute 'cname'

objC = customer()
print(objC.cname)
#objC.pname AttributeError: 'customer' object has no attribute 'pname'

# class childName(ParentClass):  Vs    def functionName(arguments):
# -----  =======  -----------         -
# childName inherits attributes and methods from ParentClass
# functionName defines behavior for the class it belongs to

class product:
  pname = 'pX'

class vendor(product):
  vname = 'Vendor A'

objV = vendor()
print(objV.pname)
print(objV.vname)


#single inheritance: vendor class inherits from product class

# Example of single inheritance with method
class product:
  pname = 'pX'
  def display_product(self):
    print(f"Product Name: {self.pname}")

class vendor(product):
  vname = 'Vendor A'
  def display_vendor(self):
    print(f"Vendor Name: {self.vname}")

objV = vendor()
objV.display_product()
objV.display_vendor()

#super allows you to call methods from the parent class
class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')
    super().display() # from python 2.7 updated - Invoking parent class display

Cobj = customer()
Cobj.display()


# using __init__ method
class product:
  def __init__(self, pname):
    self.pname = pname

class vendor(product):
  def __init__(self, pname, vname):
    super().__init__(pname)
    self.vname = vname

objV = vendor('pX', 'Vendor A')
print(objV.pname)
print(objV.vname)



#multilevel inheritance: a class inherits from a derived class

class product:
  def __init__(self, pname):
    self.pname = pname

class vendor(product):
  def __init__(self, pname, vname):
    super().__init__(pname)
    self.vname = vname

class special_vendor(vendor):
  def __init__(self, pname, vname, discount):
    super().__init__(pname, vname)
    self.discount = discount

objSV = special_vendor('pX', 'Vendor A', 10)
print(objSV.pname)
print(objSV.vname)
print(objSV.discount)


