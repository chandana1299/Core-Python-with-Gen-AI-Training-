## List of List  -> [[],[],[],...[]]
# List of Tuple -> [(),(),(),(),...()]

# Tuple of List  ---> ([],[],[])
# Tuple of Tuple  -----------------> ((),(),())
# ----------------// MD
# list []
# tuple ()

infra1=['Linux','bash','root','16Gb-RAM','i5']
infra2=['Windows','powershell','admin','32Gb-RAM','i7']
infra3=['macOS','zsh','root','16Gb-RAM','i3']
infra=[infra1,infra2,infra3]# List of lists representing different infrastructures
print(infra)

#-------------------------------
# increase OL5 server 16Gb-RAM
# add 550GB SSD to OL6 server
# add new DEB15 Linux server details to an existing list of infrastructures
deb15=['DEB15','bash','root','16Gb-RAM','i5']
infra.append(deb15)
print(infra)

# increase OL5 server 16Gb-RAM
infra[0][3] = '16Gb-RAM'

# add 550GB SSD to OL6 server
infra[1].append('550GB-SSD')

print(infra)

#list inside of tuple
infra_tuple = (infra1, infra2, infra3)
print(infra_tuple)  
# Tuple of lists representing different infrastructures
infra_tuple2 = (infra1, infra2, infra3, deb15)
print(infra_tuple2)
