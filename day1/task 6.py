## Given string S = '123456789'
# Calculate sum of the S values (or) sum of digits
# -------------------------------------------------
S = '123456789'
sum_digits = 0
for digit in S:
  sum_digits += int(digit)
print('Sum of digits:', sum_digits)