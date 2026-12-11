devices = [{'id':'R1','name':'routerA','config':'/etc/f1'},
           {'id':'R2','name':'routerB','config':'/etc/f2'},
           {'id':'R3','name':'routerC','config':'/etc/f3'}]

# Q1. determine the devices type
# Q2. display /etc/f2 file
# Q3. modify  /etc/f3 -> /etc/lib/f3.cfg
# Q4. add new key called device_status - initialize bool value

# Q1. determine the devices type
print(type(devices))

# Q2. display /etc/f2 file
for device in devices:
    if device['config'] == '/etc/f2':
        print(device)   

# Q3. modify  /etc/f3 -> /etc/lib/f3.cfg
for device in devices:
    if device['config'] == '/etc/f3':
        device['config'] = '/etc/lib/f3.cfg'
print(devices)

# Q4. add new key called device_status - initialize bool value
for device in devices:
    device['device_status'] = False
print(devices)

