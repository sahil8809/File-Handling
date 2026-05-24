# readline -> print line by line

with open("learning.txt","r") as l:
    line1 = l.readline()
    line2 = l.readline()
    line3 = l.readline()
    line4 = l.readline()
    line5 = l.readline()

    print("line 1 is :",line1.strip())
    print("line2 =",line2.strip())
    print("line3 =",line3.strip())
    print("line4 is =",line4.strip()) # line 4 and 5 prints an empty line bcoz in the learning.txt file we don't have any line4&5.
    print("line 5 is= ",line5.strip())
