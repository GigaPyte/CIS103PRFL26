ans='y'
print('\nCalorie Table Program\n')
while(ans=='y') or (ans=='Y'):
    run=input('Enter running minutes: ')
    if(len(run)==0) or (run.isspace()):
        print('Minutes cannot be blank')
    else:
        srun=int(run)
        if(srun<=5):
            srun==0
            print('Minutes must be greater than 5')
        else:
            ctl=5
            while (ctl<=srun):
                cal=ctl*4.33
                print('minutes: ',ctl,'calories: ',cal)
                ctl=ctl+5
    ans=input('Again y/n: ')
    print('-----------------------------------')
else:
    print('----done')
