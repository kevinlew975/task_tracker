import sys
import json
# Task Tracker to gain python proficiency without AI

#get input from user
#task_tracker {add} "Buy groceries"
# Adding a new task
# task_tracker add "Buy groceries"
# Output: Task added successfully (ID: 1)

data = ''

if len(sys.argv) <= 1:
    print('please add input')
    sys.exit(0)

if sys.argv[1] == "add":
    if len(sys.argv) >= 2:
        data = '{"sys.argv[2]"}'
        print(data)
    else:
        print ('please add an object')
        sys.exit(0)




#make changes to json