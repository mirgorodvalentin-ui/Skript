from xxsubtype import spamdict

workersname=[]
while True:
    print ('enter the names of workers' + str(len(workersname) + 1 ) + '(or enter nothing to stop.):')
    name=input()
    if name=='':
        break
    workersname=workersname+[name]
print('the workersname are:')
for name in workersname:
    print(' ' + name)
#====== using for whis cycle =======
supplise=['pens', 'staplers', 'flame-throwers', 'binders']
for i in range(len(supplise)):
    print('Index' + str(i) + 'in supplies is:' + supplise[i])

#==== copy() deeepcopy() modyl copy====
import copy
spam=['a', 'b', 'c', 'd', 'e', 'f', 'g',]
cheese=copy.copy(spam)
cheese[1]=42
print(spam)
print(cheese)