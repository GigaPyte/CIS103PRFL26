from datetime import date
from datetime import time
from datetime import datetime

startdt=datetime.now()
print('Program started at ',(startdt.strftime('%Y-%m-%d %H:%M:%S')))
def validate(points):        
    msg=''
    try:
        numb=float(points)
        if (numb>1000):
            msg='Points must be between 0 and 1000'
        elif (numb<0):
            msg='Points cannot be negative'
    except:
        msg='Points must be numeric'
    return msg
def read():
    rcdcnt=0
    Acnt=0
    Bcnt=0
    Ccnt=0
    Dcnt=0
    Fcnt=0
    Gcnt=0
    Ecnt=0
    inputfile='c:/temp/points.txt'
    infile=open(inputfile,'r')
    outputfile='c:/temp/grades.txt'
    outfile=open(outputfile,'w')
    errorfile='c:/temp/error.txt'
    efile=open(errorfile,'w')
    rline=infile.readline()
    while(rline !=""):          
        rcdcnt=rcdcnt+1
        rline=rline.strip()
        (idnum,name,score)=rline.split(',')
        print('ID: ',idnum)
        print('Name: ',name)
        print('Points: ',score)
        msg=validate(score)
        if msg=='':                 
            grade=float(score)
            if (grade>899) and (grade<=1000):
                print('Grade A')
                gd='A'
                Acnt=Acnt+1
            elif (grade>799) and (grade<=899):
                print('Grade B')
                gd='B'
                Bcnt=Bcnt+1
            elif (grade>699) and (grade<=799):
                print('Grade C')
                gd='C'
                Ccnt=Ccnt+1
            elif (grade>599) and (grade<=699):
                print('Grade D')
                gd='D'
                Dnct=Dcnt+1
            else:
                print('Grade F')
                gd='F'
                Fcnt=Fcnt+1
            wfile=idnum+' '+name+' '+score+' '+gd+'\n'
            Gcnt=Gcnt+1
            outfile.write(wfile)
        else:
            print(msg)       
            badfile=idnum+' '+name+' '+score+' '+msg+'\n'
            Ecnt=Ecnt+1
            efile.write(badfile)
        rline=infile.readline()        
    infile.close()
    outfile.close()
    efile.close()
    print('Number of records read: ' + str(rcdcnt))
    print("\n"+ "Number of A's: ",Acnt)
    print("\n"+ "Number of B's: ",Bcnt)
    print("\n"+ "Number of C's: ",Ccnt)
    print("\n"+ "Number of D's: "Dcnt)
    print("\n"+ "Number of F's: "Fcnt)
    print('Number of Graded Records: ',Gcnt)
    print('Number of Error Records: ',Ecnt)
def main():
    read()
    startdt=datetime.now()
    print('Program ended at ',(startdt.strftime('%Y-%m-%d %H:%M:%S')))
main()
                 
