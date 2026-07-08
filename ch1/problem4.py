import os

# specify directory path (change this to your folder)
path = "/"

# get list of contents
contents = os.listdir(path)

# print each item
for item in contents:
    print(item)