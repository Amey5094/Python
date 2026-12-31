import sys

print("Full argv list:", sys.argv)
print("Script Name:", sys.argv[0])
print("User args of 1", sys.argv[1:])
print("User args of 2", sys.argv[2:])
print("User args of 3", sys.argv[3:])
print("Total args count:", len(sys.argv))
