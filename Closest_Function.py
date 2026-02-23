x = 300

def myfunc():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    
    diff_a = abs(x - a)
    diff_b = abs(x - b)
    diff_c = abs(x - c)
    
    closest = a
    smallest_diff = diff_a
    
    if diff_b <smallest_diff:
        closest = b
        smallest_diff = diff_b
    if diff_c < smallest_diff:
         closest = c
    print("The closest value to", x, "is", closest)
    
myfunc()