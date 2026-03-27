import random
secretNumber=random.randint(1,40)
print(' Zagadano chislo ot 1 do 40. Ygaday ego')
for guessesTaken in range (1, 7):
    print('Vah var:')
    guess=int(input())

    if guess<secretNumber:
        print('predlozennoe cheslo menshe zagadannogo')
    elif guess>secretNumber:
        print('predlozennoe cheslo bolshe zagadannogo')
    else:
        break
if guess == secretNumber:
    print('yra! ygadal kollixgestvo popytok:' + str (guessesTaken))
else:
    print('net, bylo zadymano cheslo:' +str(secretNumber))