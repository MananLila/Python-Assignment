def move_robot(x,y,dir):
    if(dir == "Up"):
        y+=1
    elif(dir == "Down"):
        y-=1
    elif(dir=="Right"):
        x+=1
    elif(dir=="Left"):
        x-=1
    else:
        print("Invalid Direction")
    print("Coords of Robot are:",x,",",y)

dir = input("Enter direction to move robot in: ")
move_robot(0,0,dir)