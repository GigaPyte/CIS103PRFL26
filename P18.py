from tkinter import *
from tkinter import messagebox

def WriteSlogan(kelvtxtbox,celstxtbox,fahrntxtbox):
    value=kelvtxtbox.get()
    print(value)
    valueC=float(value)-273.15
    celstxtbox.insert(0,valueC)
    valueF=(9/5)*(float(value)-273.15)+32
    fahrntxtbox.insert(0,valueF)
def clearit(kelvtxtbox,celstxtbox,fahrntxtbox):
    kelvtxtbox.delete(0,'end')
    celstxtbox.delete(0,'end')
    fahrntxtbox.delete(0,'end')
def header(winmain):
    mainlbl=Label(winmain,text='Temperature Conversion',
                  font=('Arial Bold',20))
    mainlbl.place(x=250,y=15)
def kelvin(winmain):
    kelvinlbl=Label(winmain,text='Kelvin: ',
                      font=('Arial Bold',16))
    kelvinlbl.place(x=130,y=100)
    kelvtxtbox=Entry(winmain,width=10,
                     font=('Arial Bold',16))
    kelvtxtbox.place(x=530,y=100)
    return kelvtxtbox
def celsius(winmain):
    celsiuslbl=Label(winmain,text='Celsius: ',
                       font=('Arial Bold',16))
    celsiuslbl.place(x=130,y=200)
    celstxtbox=Entry(winmain,width=10,
                     font=('Arial Bold',16))
    celstxtbox.place(x=530,y=200)
    return celstxtbox
def fahrenheit(winmain):
    fahrenlbl=Label(winmain,text='Fahrenheit: ',
                       font=('Arial Bold',16))
    fahrenlbl.place(x=130,y=300)
    fahrntxtbox=Entry(winmain,width=10,
                     font=('Arial Bold',16))
    fahrntxtbox.place(x=530,y=300)
    return fahrntxtbox
def makebtn(winmain,kelvtxtbox,celstxtbox,fahrntxtbox):
    quitbtn=Button(winmain,text='QUIT',
                   font=('Arial Bold',12),
                   bg='white',
                   command=lambda:winmain.destroy())
    quitbtn.place(x=370,y=550)
    calcbtn=Button(winmain,text='CALC',
                   font=('Arial Bold',18),
                   bg='light green',
                   command=lambda:WriteSlogan(kelvtxtbox,celstxtbox,fahrntxtbox))
    calcbtn.place(x=250,y=450)
    clearbtn=Button(winmain,text='CLEAR',
                 font=('Arial Bold',18),
                 bg='orange',
                 command=lambda:clearit(kelvtxtbox,celstxtbox,fahrntxtbox))
    clearbtn.place(x=450,y=450)  
def main():
    winmain=Tk()
    winmain.geometry('800x600+600+300')
    winmain.title('P18 Temerature Conversion')
    winmain.configure(bg='light blue')
    header(winmain)
    kelvtxtbox=kelvin(winmain)
    celstxtbox=celsius(winmain)
    fahrntxtbox=fahrenheit(winmain)
    makebtn(winmain,kelvtxtbox,celstxtbox,fahrntxtbox)
    winmain.mainloop()
main()
