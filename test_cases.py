import subprocess
import sys

#add functionality
#add two (no json)
if sys.argv[1] == "ta2":
    clear_stuff = subprocess.run(['rm', 'data.json'])
    add_one = subprocess.run(['python3', 'main.py', 'add', 'first'])    
    add_two = subprocess.run(['python3', 'main.py', 'add', 'second'])
