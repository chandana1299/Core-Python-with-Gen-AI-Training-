
def f1(a1,a2): # Required Argu
  print("a1=",a1,"a2=",a2)

# f1() TypeError: f1() missing 2 required positional arguments: 'a1' and 'a2'
# f1(100) TypeError: f1() missing 1 required positional argument: 'a2'
# f1(10,20,30) TypeError: f1() takes 2 positional arguments but 3 were given
f1(100,200)
f1('Data1',True)
f1([],[])


def f1(a1=True,a2=100): # default arguments
  print("a1=",a1,"a2=",a2)

f1()
f1(450)
f1(15,250)
f1(a2=500)
