# printlines -> gives output as a list of all the lines

with open("learning.txt","r") as file:
    data = file.readlines()
    print("data is :",data)
    print("data of 3rd line :",data[2])

with open("students.txt","r") as file:
    file.readline()   # skip line1
    file.readline()   #skip line2
    print("line3 is : ",file.readline())