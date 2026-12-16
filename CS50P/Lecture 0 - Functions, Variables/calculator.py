"""
x = int(input("Enter x: "))
y = int(input("Enter y: "))
z = int(x) + int(y)
Then print z, Or
Could be done without x=
print(x + y)
z = round(x + y)
x = float(input("Enter x: "))
y = float(input("Enter y: "))
z = x/y
print(f"{z:.2f}")

# Rounding in a variable
#z = round(x/y, 2)
# Number formatting in an fstring
#print(f"{z:,}")

#print(z)
"""
def main():
    x = float(input("What's x? "))
    print(f"x squared is {square(x):.2f}")

def square(n):
    #n = n*n
    #n = n ** 2
    return n*n
main()
