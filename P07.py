print('\nConversion Program')
print('-----------------')
def dist():
    M=float(input('Enter Miles: '))
    K=M*1.609344
    print('Miles: ',M ,'Kilometers: ',K)
    print('-----------------')
def temp():
    F=float(input('Enter Fahrenheit: '))
    C=(F-32)*(5/9)
    print('Fahrenheit: ',F ,'Celsius: ',C)
    print('-----------------')
def weight():
    P=float(input('Enter Pounds: '))
    K=P*0.45359237
    print('Pounds: ',P ,'Kilograms: ',K)
    print('-----------------')

def main():
    dist()
    temp()
    weight()

main()
print('--done')
