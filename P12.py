def month():
    numb=[0]*12
    for x in range(0,12,1):
        numb[x]=float(input('Enter rainfall: '))
        high=max(numb)
        low=min(numb)
        total=sum(numb)
        avg=total/12
    print('Highest -> ',max(numb))
    print('Lowest -> ',min(numb))
    print('Total -> ',sum(numb))
    print('Average: ',avg)
    print('\n')
def main ():
    print('Rainfall for Chicago (2017):\n')
    month()
main()
