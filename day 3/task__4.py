# Task-2
#--------
# update ATM - pin example
# create a pin_history.log file - append mode
# to track all user entries - validpin/invalidpin/pinblocked into pin_history.log
# file
#time of the entry like import time module
# -----


import time
fobj = open('pin_history.log','a')
pin = 1234
count = 0
max = 3
while(count < max):
  p = input('Enter a pin Number:')
  count = count + 1
  if int(p) == pin:
    fobj.write(f'Success pin is matched - {count} - {time.ctime()}\n')
    print(f'Success pin is matched - {count}')
    break # exit from loop
  else:
    fobj.write(f'Failed user input pin:{p} - {time.ctime()}\n')

if(int(p) != pin):
  print('pin is blocked')

