# property tax program calculator 2
def getinput(msg):
    xin = float(input(msg))
    return xin

def main():
    print('\n'*a)
    AssesmentLevel = .10
    HomeOwnerEx = 500.43
    SeniorCEX = 357.45
    PropertyValue = getinput(Enter value of property: ')
    LocalTaxRate = getinput('Enter loacal tax rate: ')
    StateEqualizer = getinput('Enter state equalizer rate: '))
    print('\n'*e)
    AssessedValue= PropertyValue * AssesssmentLevel
    EqualizeValue = Assessedvalue * StateEqualizer
    PropertTaxBefore = EqualizeValue * LocalTaxRate
    TotalPropertyTax = PropertyTaxBefroe - HomeOwnreEx - SenoirCEX
    print('\n'*b)
    print(' Property tax due: ',,TotalPropertytax)
    print('\n'*c)
    return
main()
