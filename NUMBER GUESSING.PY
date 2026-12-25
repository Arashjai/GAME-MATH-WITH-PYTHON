import random


def get_guess() :
    '''
    Ask until the user enters a number between 1 and 20
    '''

    while True :
        number_user = input("please write your guess number in range 1 to 20 :")
        if number_user.isdigit() :              # قبل از int مطمئن شو ورودی فقط رقم است
            number_user = int(number_user)
            if 1 <= number_user <= 20 :
                break
            else :
                print("your input is out of range")
        else :
            print("your input is not a number")
    return number_user


def  moghayeseh(number_user,number_random,count_guess):
    '''
    Compare the guess and return a message
    '''
    
    if number_user == number_random :
        return (f"wow ,you win:) in {count_guess} guess\n my number was {number_random}")
    elif number_user < number_random :
        return 'your number is smaller than my number'
    else:
        return "your number is greater than my number"


def continue_game():
    '''
    Return True to play again, False to quit
    '''
    
    while True :
        vorodi = input('Do you want to play again?(y/n) :')
        vorodi = vorodi.upper()                 # تا y و Y هر دو قبول شوند
        if vorodi == "Y" :
            return True
        elif vorodi == "N" :
            return False
        else:
            print("your input just can be y or n")
        
    
number_random = random.randint(1,20)
max_guess = 3                                   # تعداد فرصت در هر دور
count_guess = 0
print("welcome to number guessing game:)\n")
print("I have a number between 1 and 20 and you have to guess it and I will tell you if your guess is smaller or greater than my number")

while True :
    count_guess += 1
    number_user = get_guess()
    res_moghayeseh = moghayeseh(number_user,number_random,count_guess)
    print(res_moghayeseh)

    if (number_user == number_random) or (max_guess == count_guess) :    # پایان دور: برد یا تمام شدن فرصت‌ها
        if number_user == number_random :       # برد
            res_coun = continue_game()
            if res_coun == False :
                break
            else :                              # شروع دور جدید
                number_random = random.randint(1,20)
                count_guess = 0
        elif max_guess == count_guess :         # باخت
            print(f'your choices are finished:(\nyou lose\nmy number was {number_random}')
            res_coun = continue_game()
            if res_coun == False :
                break
            else :
                number_random = random.randint(1,20)
                count_guess = 0