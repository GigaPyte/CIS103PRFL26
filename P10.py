def main():
    thetext = '''
       Python was conceived in the late 1980’s by Netherlands programmer
Guido Van Rossum and rolled out in 1991. Developing the language
was a hobby project for Van Rossum to keep him occupied over
Christmas, though he soon began implementing the language at
his employer Centrum Wiskunde & Informatica (CWI). The name of
the language was inspired by Monty Python’s Flying Circus, and
today users of this code often work in references to Monty Python.
Python is one of the most popular programming languages in the
world. As a scripting language that can automate a complex series
of tasks, Python is used on the back end of many web applications,
games, and digital and animated special effects. Sites like YouTube
and Instagram are among some of the titans that rely on this
language to support both front-end and back-end functionality.    
        '''
    print(thetext)

# ---------------------------------
#  put assignment statements here
# ---------------------------------
    strlen01=len(thetext)
    print('Length of the text is: ',strlen01)
    print('\n')
    strstrip=thetext.strip()
    print(strstrip)
    strlen02=len(strstrip)
    print('\n')
    print('New length of text is: ',strlen02)
    print('\n')
    strcount=thetext.count('the')
    print('The word "the" was found in the text: ',strcount,' times')
    print('\n')
    strlittle='little'
    if strlittle in thetext:
        print('The word "little" was found\n')
    else:
        print('The word "little" was not found\n')
    strtitan='titan'
    if strtitan in thetext:
        print('The word "titan" was found\n')
    else:
        print('The word "titan" was not found\n')
    strappl=thetext.find('appl')
    print('The position for character "appl" is: ',strappl)
    thetext2=thetext
    thetext2=thetext.replace('Python','PYTHON')
    print(thetext2)
    return
main()
