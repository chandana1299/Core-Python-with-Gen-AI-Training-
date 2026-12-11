# Arithmetic operators : + , -, *, /, %, **, //
#string operators : + (concatenation), * (repetition), string(inputs:str,int->str)
# Relational operators : ==, !=, >, <, >=, <=
# Comparison operators : ==, !=, >, <, >=, <=
# Logical operators : and, or, not(Single Conditional Statement) test more than one condition, combine multiple conditions
# Assignment operators : =, +=, -=, *=, /=, %=, **=, //=
# Membership operators : in, not in(Searching purpose)
# Identity operators : is, is not
# Conditional operators : if, elif, else(Any expression/function/method--> boolean value)


#------------------------------------------------
s1='Hello' 
s2='World'
# String concatenation
s3 = s1 + ' ' + s2
# String repetition
s4 = s1 * 3
print("Concatenated String:", s3)
print("Repeated String:", s4)

#Logical operators example
a = True
b = False
print("a and b:", a and b)
print("a or b:", a or b)
print("not a:", not a)

# Membership operators example
print("'Hello' in s1:", 'Hello' in s1)
print("'World' not in s1:", 'World' not in s1)

# Conditional operators example
x=10
if x > 0:
    print("x is positive")
elif x == 0:
    print("x is zero")
else:
    print("x is negative")

if(True):
    print("This is Trueblock-1")
    print("This is Trueblock-2")
    print("This is Trueblock-3")
else:
    print("This is Falseblock") 
    