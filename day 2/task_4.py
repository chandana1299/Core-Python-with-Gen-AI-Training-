# import <module>
# config_Files = <module>.fx()
config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
#
# delete 1st index
# append new config C:\\win32\\f1.cfg
# modify 0th index /etc/hosts
# Tuples are immutable, so we cannot directly delete, append, or modify elements.
# We need to convert the tuple to a list first to perform these operations.
config_list=list(config_Files)

# delete 1st index
del config_list[1]

# append new config C:\\win32\\f1.cfg
config_list.append('C:\\win32\\f1.cfg')

# modify 0th index /etc/hosts
config_list[0] = '/etc/hosts'

print(config_list)