import sys

if len(sys.argv) != 3:
    print("Usage: Python 3 151_CommandLineArgvType_Convert.py <int_num> <float_num>")
    sys.exit(1)


try:
    a = int(sys.argv[1])
    b = float(sys.argv[2])

except ValueError:
    print("Error: Please provide valid numbers.")
    sys.exit(1)

print("a+b=", a + b)
