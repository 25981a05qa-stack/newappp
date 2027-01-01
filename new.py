

attendperoid=int(input("enter total period attended"))
totalperoid=int(input("enter totsl periods happened"))

day =int(input("number of hour in a day"))

if day:
    periodattend= int(input('classs attended'))
    if periodattend:
        attendperoid +=periodattend
        totalperoid+=day
    else:
        totalperoid+=day

totalattendence=(attendperoid/totalperoid)*100
print(totalattendence)
 