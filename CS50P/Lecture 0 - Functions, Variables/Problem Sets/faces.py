"""
FOR REFERENCE
https://docs.python.org/3/builtins/stdtypes.html#string-methods
 str.replace(old, new, /, count=-1)

    Return a copy of the string with all occurrences of substring old replaced by new.
    If count is given, only the first count occurrences are replaced.
    If count is not specified or -1, then all occurrences are replaced. For example:

    'spam, spam, spam'.replace('spam', 'eggs')
    'eggs, eggs, eggs'
    'spam, spam, spam'.replace('spam', 'eggs', 1)
    'eggs, spam, spam'

    Changed in version 3.13: count is now supported as a keyword argument.
"""

def main():
    statement = input("Enter something with a smiley emoticon.")
    print(convert(statement))

def convert(statement):
    statement = statement.replace(":)", "🙂").replace(":(", "🙁")
    return statement

main()
