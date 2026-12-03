import sys
import os
import json

# Task Tracker to gain python proficiency without AI
#get input from user
#task_tracker {add} "Buy groceries"
# Adding a new task
# task_tracker add "Buy groceries"
# Output: Task added successfully (ID: 1)

data_dict = {
            "1": {
                "description" : "",
                "status" : "",
                "createdAt" : "",
                "updatedAt" : ""
            },
            "2": {
                "description" : "asdf",
                "status" : "asdf",
                "createdAt" : "asdf",
                "updatedAt" : "asdf"
            }
}
if len(sys.argv) <= 1:
    print('please add input')
    sys.exit(0)

if sys.argv[1] == "add":
    if len(sys.argv) >= 2:
        data = sys.argv[2]
        print(data)
    else:
        print ('please add an object')
        sys.exit(0)

json_data = json.loads(data)

#make changes to json