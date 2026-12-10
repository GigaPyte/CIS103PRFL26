import math
print('Area of a rectangle: ')
width=int(input('Enter width: '))
heightR=int(input('Enter height: '))
Arect=width*heightR
print(Arect)
print('\n'*2)
print('Area of a triangle')
base=int(input('Enter base: '))
heightT=int(input('Enter height: '))
Atri=base*heightT/2
print(Atri)
print('\n'*2)
print('Area of a circle: ')
radius=int(input('Enter radius: '))
Acirc=math.pi*radius**2
print(Acirc)
