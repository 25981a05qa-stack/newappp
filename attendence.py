status=int(input())
attendperoid=78
totalperoid=123
if status:
    attendperoid += 1
    totalperoid += 1
    totalattendence=(attendperoid/totalperoid)*100
else:
    totalperoid+=1
    totalattendence=(attendperoid/totalperoid)*100
print(totalattendence)
