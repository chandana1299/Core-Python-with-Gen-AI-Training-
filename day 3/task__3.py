
# Task-3
# ----------
# 1. Create an empty dict
# 2. read a networks.cfg file - read line by line
#     split each line into multiple values based on =
#     store the key-value pairs in the dictionary
#    initiliaze splitted values to dict(key=value)
# 3. update:
#   onboot=true
#   botoprot=static
# 4. add:
#      IPADDR=10.20.30.40
#      PREFIX=24
#      DOMAIN=example.com
#      DNS1=122.344.55.55
#      DNS2=333.444.23.44
#5.display-updated dictionary
#6.create a new network config file (ex:new_networks.cfg)
#7.. write updated dict data -> new_networks.cfg file
#                                (INI format) onboot=true
#-------------------------------------------------------------------


#1.create an empty dict and read the file

config={}
filename='networks.cfg'
with open("C:/Users/Admin/Documents/training/day 3/networks.cfg") as f:
    for line in f:
        line = line.strip()
        if line and '=' in line:
            key, value = line.split('=', 1)
            config[key] = value
print(config)

#3.update
config['onboot'] = 'true'
config['bootproto'] = 'static'

#4.add
config['IPADDR'] = '10.20.30.40'
config['PREFIX'] = '24'
config['DOMAIN'] = 'example.com'
config['DNS1'] = '122.344.55.55'
config['DNS2'] = '333.444.23.44'

#5.display-updated dictionary
print(config)

#6.create a new network config file (ex:new_networks.cfg)
new_filename = 'new_networks.cfg'

#7.. write updated dict data -> new_networks.cfg file
with open(new_filename, 'w') as f:
    for key, value in config.items():
        f.write(f"{key}={value}\n")

print(f"Updated network configuration has been written to {new_filename}")

#10.defining a function to update network configurationdef f1():
def f1():
  networks = {}
  return networks


def f2(networks):
  with open('C:/Users/Admin/Documents/training/day 3/networks.cfg','r') as fobj:
    for var in fobj.readlines():
      var = var.strip()
      K,V = var.split('=')
      networks[K] = V
  return networks

def f3(networks):
  for var in networks:
    print(f'{var} - {networks[var]}') # display key-value

def f4(networks):
  networks['onboot'] = 'true'
  networks['bootproto'] = 'static'
  networks['IPADDR'] = '10.20.30.40'
  networks['PREFIX'] = 24
  networks['DOMAIN'] = 'example.com'
  networks['DNS1'] = '122.344.55.55'
  networks['DNS2'] = '333.444.23.44'
  return networks



empty_networks = f1()
file_networks = f2(empty_networks)
f3(file_networks)
updated_networks = f4(file_networks)
print('\n Updated dict de')
f3(updated_networks)


