# set  - Collection of unordered items
# ----
#   |-> is not index based
#   |-> is not key:value pair
#   |-> not allows duplicate item - only unique items are stored


s = {1, 2, 3, 3, 4}
print(s)

#---------------------------------------
L = ['data1','data2','data2','data2','data3','data3']
print(len(L))
print(len(set(L)))
print(set(L))


#---------------------------------------
s={'D1','D2'}
s.add('D3') # setname.add(Single)
s.update(['D4','D5','D3']) # setname.update(collection)
print(s)


#---------------------------------------
s={'D1',10,20,30,40,50}
s.remove(10) # 1
s.discard(30) # 2
s.pop()
print(s)


#---------------------------------------
log1 = ['systemd','init','apache2','httpd']
log2 = ['init','apache2','prometheus','winutils']

set(log1) # typecast to set
set(log2) # typecast to set

# union            |    <or>  union()
# intersection     &     <or> intersection()
# difference       -     <or>  difference()
# symmetric_difference   ^  <or> symmetric_difference()

S1 = set(log1) # typecast to set
S2 = set(log2) # typecast to set

S1|S2 # union
S1&S2 # intersection
S1-S2 # difference
S1^S2 # symmetric_difference
print(S1|S2) # union
print(S1&S2) # intersection
print(S1-S2) # difference
print(S1^S2) # symmetric_difference


#Union a | b a.union(b) All elements from both sets
#Intersection a & b a.intersection(b) Elements present in both sets
#Difference a - b a.difference(b) In a but not in b
#Symmetric Difference a ^ b a.symmetric_difference(b) In a or b, but not both

