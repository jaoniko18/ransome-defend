#memory usage: O(m), m = size of the file
#time complexity: O(n*m), n = amount of files
#I/O complexity: high due to repeteadly reading the file from disk


import os
import time

FILE = "test.txt"
STATE = f".{FILE}.tabs"

# init
if not os.path.exists(STATE):
    with open(STATE, "w") as f:
        f.write("0")

def read_tabs():
    return int(open(STATE).read())

def write_tabs(val):
    with open(STATE, "w") as f:
        f.write(str(val))

def read_content():
    return open(FILE).read()

# YOUR expected changes
my_tabs = 0

last_content = read_content()

print("Monitoring...")

while True:
    new_content = read_content()

    if new_content != last_content:
        # step 1: increase total tabs
        total_tabs = read_tabs() + 1
        write_tabs(total_tabs)

        print(f"Total changes = {total_tabs}")

        # step 2: check against your expected changes
        if total_tabs > my_tabs:
            print("⚠️ External change detected!")

        last_content = new_content

    time.sleep(1)