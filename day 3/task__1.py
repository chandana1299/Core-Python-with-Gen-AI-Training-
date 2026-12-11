
#findstr/grep command demonstration
#---------------------------------
#1.open and read input file -line by line
#2.use membership operator -search a  pattern
#3.display the matched pattern lines only - if only style


with open('C:\\Users\\Admin\\Documents\\training\\day 3\\emp.csv','r') as fobj:
  for line in fobj:
    if 'sales' in line:
      print(line.strip())
