# Demonstrating list append and pop operations
L = []
L.append('data1')
L.append(['D1','D2'])
# L.append() # Error
# L.append("D1","D2") # Error
####
L.pop(1)
L.pop()

# def pop(index = -1):
#

L.pop(1,2) # Error
## pop() accepts only one argument (index); it removes only one element at a time.
