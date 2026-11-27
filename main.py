x_offset = -4.837
z_offset = -6.317


while True:
    x_cords = float(input("Enter x coords :- "))
    z_cords = float(input("Enter z coords :- "))
    ink_x = ((x_cords+0.5)-x_offset)*10
    ink_y = ((z_cords+0.5)-z_offset)*10
    print("x coords in ink :- ",ink_x)
    print("y coords in ink :- ",ink_y)
    
    
