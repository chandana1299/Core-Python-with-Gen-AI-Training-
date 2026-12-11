# [Instance-Host]
#  - OS name
#  - vm.cfg
#  - IPAddress
#  - portNumber

# list of dict

# dict of list

#--------------------------------------------------

#list of dict

instance_hosts = [
    {'OS name':'Linux','vm.cfg':'/etc/vm1.cfg','IPAddress':'192.168.1.1','portNumber':22},
    {'OS name':'Windows','vm.cfg':'/etc/vm2.cfg','IPAddress':'192.168.1.2','portNumber':3389}
]
for host in instance_hosts:
    print(host)



#-------------------------------------------------- 
# for dict of list 
dict_of_lists = {
    'OS name': ['Linux', 'Windows'],
    'vm.cfg': ['/etc/vm1.cfg', '/etc/vm2.cfg'],
    'IPAddress': ['192.168.1.1', '192.168.1.2'],
    'portNumber': [22, 3389]
}
for key in dict_of_lists:
    print(f'{key}: {dict_of_lists[key]}')


#--------------------------------------------------
import pprint
pprint.pprint(dict_of_lists)