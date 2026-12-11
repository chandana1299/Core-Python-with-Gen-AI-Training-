pin = 1234
count = 0
max = 3
while(count < max):
  p = input('Enter a pin Number:')
  count = count + 1
  if int(p) == pin:
    print(f'Success pin is matched - {count}')
    break # exit from loop

if(int(p) != pin):
  print('pin is blocked')

