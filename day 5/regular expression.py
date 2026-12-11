
# Regular expression
# -----------------------
# Search
# Substitute
# Split
# --------// regx operations
# in python -> re module
#
# Search ->  re.search() -> re.search('pattern_str','input_str',re.I) -> <object>/None
#            re.findall() ->re.findall('pattern_str','input_str',re.I)-> List/[]


import re
re.search('sales','101,raj,sales,pune')
if re.search('sales','101,raj,sales,pune'):
  print('Yes - Given pattern is Matched')
else:
  print('Sorry - Given pattern is not-matched')

if re.search('prod','101,raj,sales,pune'):
  print('Yes - Given pattern is Matched')
else:
  print('Sorry - Given pattern is not-matched')