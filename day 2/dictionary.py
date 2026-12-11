#Dictonary
# A dictionary is a collection of key-value pairs.
# Syntax: {key1: value1, key2: value2, ...}
#Not index based
#mutable
#dict key must be unique; value can duplicate
#{}
#dictName={key1: value1, key2: value2, ...}
# os env -dict
# system property,webscraping,online form,JSON object,API responsees,metadata- example areas where we use dictonary

emp = {'eid':123,'ename':'Raj','edept':'sales'}
print(type(emp))
print(len(emp))

for var in emp:
    print(var)  # prints the keys of the dictionary

for val in emp:
    print(emp[val]) #prints the values of the dictionary


#-------------------------------
 #How to modifi an existing dict data
# dictName[oldKey] = UpdateValue
#
d={'K1':100,'K2':1.44,'K3':'demoA','K4':True}
print(d)

#------------------------------------------
d['K2'] = "/etc/networks" # modification
print(d)



# dictName[oldKey] = UpdateValue  - modification
# Vs
# dictName[newKey] = Value        - adding new data
d['K5'] = "newValue"  # adding new data
print(d)


#------------------------------------------
d['K2'] = '/var/log/r1.log' # modification
d['K5'] = '10.20.30.40'     # adding new data
print(d)


#------------------------------------------
# To delete nth record from dict
# dictname.pop(inputKey) ->removedValue
#
d.pop('K3')
print(d)

#------------------------------------------
# To delete all records from dict
# dictname.clear()
d.clear()
print(d)
