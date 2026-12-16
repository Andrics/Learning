"""
#Ask user for their name
name = input("What's your name? ")

# Say hello to user
print("Hello, " + name)
print("Hello,", name)

print("Hello, ", end="")
print(name)

print("Hello, ", name, sep='  ')

print (f"Hello, {name}")

name = input("What's your name? ").strip().title()
#rstrip, lstrip
#Remove Whitespace and Capitalize
#name = name.strip().title()
#Capitalize word
#name = name.capitalize()
name = input("What's your name? ").strip().title()
first, last = name.split(" ")
print(f"Hello, {first}")
"""
def hello(name="world"):
    print(f"Hello, {name}")

def main():
    name = input("What's your name? ")
    hello(name)

main()
