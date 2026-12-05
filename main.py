import sys
import os
import json
import subprocess

# Task Tracker to gain python proficiency without AI
#get input from user
#task_tracker {add} "Buy groceries"
# Adding a new task
# task_tracker add "Buy groceries"
# Output: Task added successfully (ID: 1)
does_exist = False
data_dict = {}
if os.path.exists('data.json'):
    does_exist = True
    with open("data.json", "r", encoding="utf-8") as f:
        x = json.loads(f)
        print(type(x))
        data_dict = json.loads(f)
        print('here')
if does_exist:
    rm_json = subprocess.run(['rm', 'data.json'])

#capture data from argument; start with just add
if len(sys.argv) <= 1:
    print('please add input')
    sys.exit(0)

if sys.argv[1] == "add":
    if len(sys.argv) >= 2:
        if len(data_dict) < 1:
            position = 1
        else:
            position = len(data_dict) + 1
        data_dict.update({((position)) : {"description" : sys.argv[2],
                                        "status" : "To Do", 
                                        "createdAt" : "", 
                                        "updatedAt": ""}})

    else:
        print ('please add an object')
        sys.exit(0)

if sys.argv[1] == "update":
    if len(sys.argv) == 4:
        data_dict[sys.argv[2]]['description'] = sys.argv[3]
    else:
        print('wrong number of args to update')
        sys.exit(0)

if sys.argv[1] == "delete":
    if len(sys.argv) == 3:
        data_dict.pop(sys.argv[2])
    else:
        print('wrong number of args to delete')
        sys.exit(0)

if sys.argv[1] == "mark-in-progess":
    if len(sys.argv) == 3:
        data_dict[sys.argv[1]]['status'] = "In Progress"
    else:
        print('wrong number of args to mark in progress')
        sys.exit(0)

if sys.argv[1] == "mark-done":
    if len(sys.argv) == 3:
        data_dict[sys.argv[1]]['status'] = "Done"
    else:
        print('wrong number of args to mark done')
        sys.exit(0)

if sys.argv[1] == "list" and len(sys.argv) == 2:
    print(data_dict)

if sys.argv[1] == "list" and sys.argv[2] == 'done':
    done_dict = {}
    for item in data_dict:
        if item['status'] == 'done':
            done_dict.update({item : item['description']})
    print(done_dict)

if sys.argv[1] == "list" and sys.argv[2] == 'todo':
    todo_dict = {}
    for item in data_dict:
        if item['status'] == "To Do":
            todo_dict.udpate({item: item['description']})
    print(todo_dict)

if sys.argv[1] == "list" and sys.argv[2] == "in-progress":
    inprog_dict = {}
    for item in data_dict:
        if item['status'] == 'In Progress':
            inprog_dict.update({item : item['description']})
    print(inprog_dict)

#push to json
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data_dict, f, indent=4, sort_keys=True, ensure_ascii=False)

