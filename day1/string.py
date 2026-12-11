

# Python - String
# -------------------
# str '' <or> ""
# Collection of chars
# index based [index] ->singleChar
# supports slicing - range / group of chars
# immutable


s='python' #  s | p | y | t | h | o | n |
#               | 0 | 1 | 2 | 3 | 4 | 5 | <== index
#               |-6 |-5 |-4 |-3 |-2 |-1 | <== negative index
                
print(s[0])
print(s[3])
print(s[5])
print(s[-1])
print(s[-2])       
print(s[1:4])
print(s[:3])
print(s[2:])
print(s[:])
print(s[::2])
print(s[1::2])
print(s[::-1])


# string methods
# ------------------
# function Vs method
# --------    --------
# |               |__ object.functionCall - OOPs
# directCall - Procedure style

s = 'python'
s.upper() # Vs upper(s)
s.lower() # Vs lower(s)
s.capitalize() # Vs capitalize(s)
s.title() # Vs title(s) 
s.strip() # Vs strip(s)
s.find('t') # Vs find(s, 't')
s.replace('t', 'T') # Vs replace(s, 't', 'T')
s.split('t') # Vs split(s, 't')
s.join(['p', 'y', 't', 'h', 'o', 'n']) # Vs join(['p', 'y', 't', 'h', 'o', 'n'])
