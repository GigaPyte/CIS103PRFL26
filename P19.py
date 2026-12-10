from tkinter import *

def main():
    winmain=Tk()
    winmain.title('P18 GUI Graphics')
    color='white'
    wcan=Canvas(winmain,bg=color,
                width=800,height=800)
    wcan.pack()
    wcan.create_oval(50,25,750,750,
                     outline='light green',width=6)
    wcan.create_oval(175,150,375,350,
                     fill='red',outline='red')
    wcan.create_oval(425,150,625,350,
                     fill='blue',outline='blue')
    wcan.create_line(260,460,540,460,fill='yellow',width=40)
    points=[260,660,540,660,400,770,260,660]
    wcan.create_polygon(points,outline='black'
                        ,width=30)
    winmain.mainloop()
main()
    
