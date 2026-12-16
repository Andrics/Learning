def main():
    Mass = int(input("Enter Mass(m) to calculate Energy(E):\n"))
    # Since speed of light is squared (E = mc^2)
    Speed_Of_Light = 300000000 * 300000000
    Energy = Mass * Speed_Of_Light
    print(Energy)

main()
