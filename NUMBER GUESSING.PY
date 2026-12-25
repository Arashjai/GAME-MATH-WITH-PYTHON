def get_guess() :
    '''
    function for get input
    '''

    number_user = input("please write your guess number in range 1 to 20 :")
    number_user = int(number_user)
    return number_user


def  moghayeseh(number_user,number_random,count_guess):
    '''
    function for guess the number
    '''
    
    if number_user == number_random :
        return (f"wow ,you win:) in {count_guess} guess\n my number was {number_random}")
    elif number_user < number_random :
        return 'your number is smaller than my number'    
    else:
        return "your number is greater than my number"


def continue_game():
    '''
    function for continue the game
    '''
    vorodi = input('Do you want to play againg?(y/n) :')
    vorodi = vorodi.upper()
    if vorodi == "Y" :
        return True
    elif vorodi == "N" :
        return False
    
    

#main program:
    
import random
number_random = random.randint(1,20)
count_guess = 0
print("welcome to number guessing game:)\n")
print("I have a number between 1 and 20 and you have to guess it and I will tell you if your guess is smaller or greater than my number")
while True :
    count_guess += 1
    number_user = get_guess()
    res_moghayeseh = moghayeseh(number_user,number_random,count_guess)
    print(res_moghayeseh)
    if number_user == number_random :
        res_coun = continue_game() 
        if res_coun == False :
            break
        else :
            number_random = random.randint(1,20)
            count_guess = 0


            
            