
# Regx chars
# ------------
# 1. Basic Regular Expression (BRE) - Single pattern
# --------------------------------------------------------
#   ^  $  ^pattern$  ^$ . .* [] ^[] []$  [^]

# ^  ->  ^pattern
# $  ->   pattern$
#  ^pattern$ --> pattern only
#  ^$ ---> empty line
#  . ---> Any Single Char
#  .* ---> List of ALL

#  [] -> SingleChar

#  [Aa]run --> Arun arun //OK

#  [Aavk][rR]un
#  -------------//4chars
#  Arun ARun vrun vRun krun kRun
#  --------------------------------//OK

# [a-z] - match any lowercase chars
# [A-Z] - match any uppercase chars
# [a-zA-Z] - match any alpha
# [0-9] - match any digits  <or>  \d
# [a-zA-Z0-9] - match any alpha numbers <or> \w

# ^[A-Za-z].*[0-9]$
# ---------------------


# 2. Extended Regular Expression (ERE) - Multiple pattern
#   | ()  +  {}
#
#   |  -> OR
#   () -> Grouping
#   +  -> One or more
#   {} -> Exact number of occurrences


# pattern1|pattern2 ->any order /any one pattern is matched ->True

# (pattern1)(pattern2) ->both pattern should match same order
# (sales)(pune) ->'punesales' ->Notmatch
#                  salespune ->OK

# <pattern>+  -> 1 or more
#  ab+c
#   |  ---> abc abbbbbbbbbbbbbbbbbc //OK

# ^\s+ - line starts with 1 or more space

# {}
# ---
# ab{3}c       ->  abbbc
# ab{3,}c      ->  abbbc abbbbbbbbbbbbbbbbbbbbbbbc //OK     abc abbc //Not-Matched
# ab{3,5}c    -->  abbbc abbbbc abbbbbc //OK

import re


s = 'langchain is a genai development framework'
re.findall('....$',s)

re.findall('...dev...',s) #   <CHAR><CHAR><CHAR><dev><CHAR><CHAR><CHAR>
re.findall('dev.*',s)
re.findall('.*framework$',s) # Match everything ending with 'framework
print(re.findall('.*framework$',s)) 
print(re.findall('^langchain',s)) # Match string starting with 'langchain'
print(re.findall('genai',s)) # Match 'genai' anywhere in the string

print(re.findall('^langchain.*framework$',s)) # Match string starting with 'langchain' and ending with 'framework'