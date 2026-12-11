# Task
# read a n value from <STDIN>
# test - input n value is numerical string ->type cast to int
#                                          -> do simple arithmetic
#                                          -> display result
#                          |->NOT numerical string
#                                  |->input string is not number Type
#
# isdigit()
# ----------//method
n = input("Enter a value: ")
if n.isdigit():
    n = int(n)
    print("Arithmetic result:", n + 10)  # Example arithmetic operation
else:
    print("Input string is not number Type") 