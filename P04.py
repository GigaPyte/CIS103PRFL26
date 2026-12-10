name=input('Enter first or last name only: ')
lenstr=len(name)
if(lenstr==0) or (name.isspace()):
    print('Name cannot be blank')
elif(name.isnumeric()):
    print('Name must be alphabetic')
elif(name.isalpha()) and (lenstr<3):
    print('Name too short')

acct=input('Enter Account Number: ')
lenacct=len(acct)
if(acct.isalpha()):
    print('Account number must be numeric')
elif(acct.isspace()):
    print('Account number cannot be blank')
elif(lenacct<9) or (lenacct>9):
    print('Account number must be 9 digits')

spay=input('Enter Payment Amount: ')
if(len(spay)==0) or (spay.isspace()):
    print('Payment cannot be blank')
else:
    pay=float(spay)
    if(pay==0):
        print('Payment cannot be zero')
    elif(pay<0):
        pay==0
        print('Payment cannot be negative')
    else:
        print('\n')
        print('Name: ',name, ' ', 'valid')
        print('Account Number: ',acct, ' ', 'valid')
        print('Payment: ',pay, ' ', 'valid')
        
