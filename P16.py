import sys
sys.setrecursionlimit(5000)
def sum(n):
    if n==1:
        return n
    else:
        return n+sum(n-1)
def main():
    ans='Y'
    while (ans.upper()=='Y'):
           numb=int(input('Enter a number-> '))
           a=sum(numb)
           print('  ',numb,'  sum is -> ',a,end=' ')
           ans=input('\nAnother number (y/n): ')
    print('-- ','done',' --')
main()
