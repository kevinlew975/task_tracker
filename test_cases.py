import subprocess
import sys

#add functionality
#add two (no json)

if sys.argv[1] == ("taA" or "ta2"):
    clear_stuff = subprocess.run(['rm', 'data.json'])
    add_one = subprocess.run(['python3', 'main.py', 'add', 'first'])    
    add_two = subprocess.run(['python3', 'main.py', 'add', 'second'])

if sys.argv[1] == ("taA" or "ta2"):
    clear_stuff = subprocess.run(['rm', 'data.json'])
    add_one = subprocess.run(['python3', 'main.py', 'add', 'first'])    
    add_two = subprocess.run(['python3', 'main.py', 'add', 'second'])
    add_three = subprocess.run(['python3', 'main.py', 'add', 'third'])

if sys.argv[1] == "tu1":
    clear_stuff = subprocess.run(['rm', 'data.json'])
    #WIP
        