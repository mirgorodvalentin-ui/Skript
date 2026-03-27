import random


messages=['it is certain', 'it is decidedly so', 'yes definitely', 'reply hazy try again', 'ask again later', 'concentrate and ask again', 'my reply is no', 'outlook nor so good', 'very doubtful']
print(messages[random.randint(0, len(messages)-1)])

name='Zoppi a cat'
newname=name[0:6]+ 'the' + name[7:12]
print(name)
print(newname)
