pounds=float(input('Enter number of pounds to purchase: '))
price=0.99
gsales=pounds*price
if(pounds>0):
    if(pounds>0 and pounds<=9.99):
        disper=0
    elif(pounds>=10 and pounds<100):
        disper=0.10
    elif(pounds>=99.99 and pounds<1000):
        disper=0.20
    elif(pounds>=999.99 and pounds<10000):
        disper=0.30
    elif(pounds>=10000):
        disper=0.40
    else:
        disper=0
    discamt=gsales*disper
    final=gsales-discamt
    print('Number of pounds: ',pounds)
    print('Gross sales: ',gsales)
    print('Discount: ',discamt)
    print('Final Amount: ',final)
else:
    print('Cannot be negative or zero')
