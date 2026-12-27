gender=input('Enter gender(M/F):')
age=int(input('Enter age:'))
if(gender=='F'):
    if(age>=18):
        print('Girls are eligible for marriage.')
    else:
        print('Girls are not eligible for marriage.')
        if(age>=21):
            print('Boys are eligible for marriage.')
        else:
            print('Boys are not eligible for maarriage.')
    