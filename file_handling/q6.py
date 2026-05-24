# with open("students.txt","r") as f:
#     content = f.read().strip()
#     print("content is :",content)


import os
with open ("students.txt","r") as f:
    data = f.readlines()
    print("length = ",len(data))

