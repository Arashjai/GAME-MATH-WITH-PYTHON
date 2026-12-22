# functions and calculations:

def addition(num1, num2):
    '''
    function addition +
    '''
    res = f'{num1} + {num2} = {num1 + num2}'
    return res


def subtraction(num1, num2):
    '''
    function subtraction -
    '''
    tafrigh = f'{num1} - {num2} = {num1 - num2}'
    return tafrigh


def multiplication(num1, num2):
    '''
    function multiplication *
    '''
    zarb = f'{num1} * {num2} = {num1 * num2}'
    return zarb


def division(num1, num2):
    '''
    function division
    '''
    if num2 == 0:
        return 'Division is not ok'

    taghsim = f'{num1} / {num2} = {num1 / num2}'
    return taghsim


def power(num1,num2) :
    '''
    function power **
    '''
    tavan = f'{num1 ** num2}'
    return tavan


# main program:
run = True
while run:
    # get input numbers:
    print('please write a number1:', end="\t")
    number_1 = float(input())

    print('please write a number2:', end="\t")
    number_2 = float(input())

    # choose operation:
    jam = "1.Addition"
    tafrigh = "2.Subtraction"
    zarb = "3.multiplication"
    taghsim = "4.Division"
    tavan = "5.power"

    print(f'please select operation:\n {jam}\n {tafrigh}\n {zarb}\n {taghsim}\n {tavan}')
    select_op = input()

    # after select operation:
    if select_op == "1":
        print(f'sum two numbers is: {addition(number_1, number_2)}')

    elif select_op == "2":
        print(f'Subtraction two numbers is: {subtraction(number_1, number_2)}')

    elif select_op == "3":
        print(f'multiplication two numbers is: {multiplication(number_1, number_2)}')

    elif select_op == "4":
        print(f'Division two numbers is: {division(number_1, number_2)}')
    elif select_op == "5" :
        print(f'{number_1} be tavan {number_2} is :{power(num1=number_1,num2=number_2)}')
    else:
        print('this is invalid input select')
    #exit the loop or continue:
    print("do you want to continue? (y/n)")
    yes = input()
    if yes == "y" :
        run = True
    else:
        run = False
#end
        
            
            