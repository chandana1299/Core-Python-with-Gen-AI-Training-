# List Tuple Dict set and MD
# File Handling

pname = 'Laptop'
pcost = 59999.45
pid = 123
pstatus = True
# -------------- initialization

# List - Collection of different types of value
# -----  [] , index based , slicing , mutable(add/modify/delete)
# ListName = [list of items]

# List Tuple Dict set and MD
# File Handling

prod_info = ['Laptop',59999.45,123,True]
print(type(prod_info))
print(len(prod_info))


# To fetch/get single item from given list
# listName[index] ->Value
# --------   |--->IndexError if index is outof range
#   |->NameError if variable is not defined

print(prod_info[0] )# Fetch first item from the list
print(prod_info[1] )# Fetch second item from the list
print(prod_info[-1] )# Fetch last item from the list

for var in prod_info:
  print(var)

#--------------------------------------------
for var in 'hello':
  print('TestMessage',var)

print('') # empty line

for var in ['hello']:
  print('DevMessage:',var)


#-----------------------------------------------
# list is mutable
# To modify an existing item
# listName[OldIndex] = UpdatedValue
L=['D1','D2',140,44.32,True,'D3']
L[1] = 'Demo1' # modification
print(L)


# listName.pop(index) -> removedValue
# listName.pop() -> removeLastIndexValue
#  -- Vs
#  del(ListName[index]) ->None


v = 'i likes python'
v = v.replace('python','java')
print(v)


v = v.replace('python','java')
print(v)



#---------------------------------
L=['Unix','Winx']
print(len(L)) # 2

# How to Add new item to an existing list?
#  1. ListName.append(value) ->None
#  2. ListName.insert(index,value) ->None
L.append('Linux')
print(L)

L.insert(1,'MacOS')
print(L)
