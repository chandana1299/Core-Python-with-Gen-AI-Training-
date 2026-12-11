#functional programming
#-----------------------------------
#1.lambda
#2.list comprehension
#3.iterator,generator
#4.map,filter,reduce -->> functional code

#----------------------------------------
## lambda
#  lambda - python keyword
#  unamed function
#  function call with args and return value
#  lambda <list of args>:basicOperation
#    ------------------------------------------
def f1(a1,a2):
  return a1+a2
f1(10,20) # named function call with args

# lambda function
f2 = lambda a1,a2: a1+a2
f2(10,20) # lambda function call with args
print(f2(10,20))
print(f1(10,20))