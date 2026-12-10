import random
import time
def powball():
    pblist=[]
    while (len(pblist)<5):
        a=random.randint(1,69)
        if a not in pblist:
            pblist.append(a)
    pblist.sort()
    print(pblist)
def megmil():
    mmlist=[]
    while (len(mmlist)<5):
        a=random.randint(1,70)
        if a not in mmlist:
            mmlist.append(a)
    mmlist.sort()
    print(mmlist)
def luck():
    ldlist=[]
    while (len(ldlist)<5):
        a=random.randint(1,45)
        if a not in ldlist:
            ldlist.append(a)
    ldlist.sort()
    print(ldlist)
def lot():
    ltlist=[]
    while (len(ltlist)<5):
        a=random.randint(1,52)
        if a not in ltlist:
            ltlist.append(a)
    ltlist.sort()
    print(ltlist)
def main():
    ans='y'
    while ans.upper()=='Y':
        selection=0
        while selection!='9':
            print("Let's play Illinois Lottery!\n")
            print(' '*10,'Select game: \n')
            print('1 Powerball')
            print('2 Megamillion')
            print('3 Luckyday')
            print('4 Lotto')
            print(' ')
            print('9 Quit\n')
            selection=input('Select 1,2,3,4 or 9 [to quit]: ')
            if selection=='1':
                print('\n Power Ball\n')
                powball()
            elif selection=='2':
                print('\n Mega Million\n')
                megmil()
            elif selection=='3':
                print('\n Lucky Day\n')
                luck()
            elif selection=='4':
                print('\n Lotto\n')
                lot()
            elif selection=='9':
                break
            else:
                print('Invalid menu selection\n')
                time.sleep(2)
        ans=input('Again y/n: ')
main()
