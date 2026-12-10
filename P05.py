print('-- Program start')
print('Table codes: A=add, S=subtract, M=multiple, D=divide')
table=input('Select table code: ')
numb=input('Enter number for table: ')
if table=='A':
    print('Add')
    tabnum=float(numb)
    x=1
    for x in range(1,11,1):
        ttl=float(tabnum+x)
        print(ttl,' = ',numb,' + ',x)
elif table=='S':
    print('Subtract')
    tabnum=float(numb)
    x=1
    for x in range(1,11,1):
        ttl=float(tabnum-x)
        print(ttl,' = ',numb,' - ',x)
elif table=='M':
    print('Multiple')
    tabnum=float(numb)
    x=1
    for x in range(1,11,1):
        ttl=float(tabnum*x)
        print(ttl,' = ',numb,' * ',x)
elif table=='D':
    print('Divide')
    tabnum=float(numb)
    x=1
    for x in range(1,11,1):
        ttl=float(tabnum/x)
        print(ttl,' = ',numb,' / ',x)
else:
    print('invalid code')
print('---done')
