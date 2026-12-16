"""
FOR REFERENCE
https://docs.python.org/3/builtins/stdtypes.html

 str.casefold()

    Return a casefolded copy of the string. Casefolded strings may be used for caseless matching.

    Casefolding is similar to lowercasing but more aggressive because it is intended to remove all case distinctions in a string.
    For example, the German lowercase letter 'ß' is equivalent to "ss".
    Since it is already lowercase, lower() would do nothing to 'ß'; casefold() converts it to "ss". For example:

    'straße'.lower()
    'straße'
    'straße'.casefold()
    'strasse'

    The casefolding algorithm is described in section 3.13.3 ‘Default Case Folding’ of the Unicode Standard.

    Added in version 3.3.
"""


def main():
    print("<Indoor Voice Generator>")
    statement = input("Enter something to turn it into an \"Indoor Voice\": ")
    print(statement.casefold())
main()
