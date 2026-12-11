# Task
# Write a python program:
# Create an empty list and display no.of items using len() ->0
# use - while loop - limit is 5
#        - read a deviceName from <STDIN>
#        - append/add input deviceName to an existing list
# display no.of items ->5
# using for loop - display device names one by one 
#and dont allow the duplicate device names in the list and use membership operator (in)

device_list=[]
print(len(device_list))
i = 0
while i < 5:
    device_name = input("Enter device name: ")
    if device_name not in device_list:
        device_list.append(device_name)
        i += 1
    else:
        print("Duplicate device name not allowed")

print(len(device_list))

for device in device_list:
    print(device)



#End of program
