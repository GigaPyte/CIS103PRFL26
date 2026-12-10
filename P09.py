def acres():
    acre=input('Enter acres: ')
    nacre=float(acre)
    hect=nacre*0.04047
    print(acre,' converts to ',hect,' hectares')
    print(' '*10)
def quarts():
    quart=input('Enter quarts: ')
    nquart=float(quart)
    liters=nquart*0.946353
    print(quart,' converts to ',liters,' liters')
    print(' '*10)
def fahren():
    fahr=input('Enter Fahrenheit: ')
    nfahr=float(fahr)
    kelvin=(nfahr-32)*(5/9)+273.15
    print(fahr,' converts to ',kelvin,' kelvin')
    print(' '*10)
def main():
    try:
        ans='y'
        print('Conversion Program\n')
        acres()
        quarts()
        fahren()
        ans=input('Again y/n? ')
        if (ans=='y'):
            return main()
        else:
            print('--done')
    except:
        print('Input error')
        ans=input('Again y/n? ')
        if ans=='y':
            return main()
        else:
            print('--done')
main()
