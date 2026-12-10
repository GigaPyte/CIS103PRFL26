def roman():
    dict={1:'I',2:'II',3:'III',4:'IV',5:'V',6:'VI',7:'VII',
          8:'VIII',9:'VIX',10:'X',11:'XI',12:'XII',13:'XIII',
          14:'XIV',15:'XV',16:'XVI',17:'XVII',18:'XVIII',
          19:'XIX',20:'XX',21:'XXI',22:'XXII',23:'XXIII',24:'XXIV'}
    numb=1
    ans='Y'
    while ans.upper()=='Y':
        try:
            numb=int(input('Enter a number: '))
            if numb in dict:
                print(numb ,'was found in dictionary')
                print('Roman numeral: ',dict[numb])
            elif numb not in dict:
                print(numb ,'is not found in dictionary')
                ans=input('Would you like to add to dictionary? ')
                romnum=input('Enter Roman numeral: ')
                dict[numb]=romnum
        except:
            print('Done')
        ans=input('Run again (y/n): ')
    print(dict)
def main():
    roman()
main()
