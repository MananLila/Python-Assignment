import math 

point1_str = input("Enter the first point: ")
point2_str = input("Enter the second point: ")


point1 = [float(x) for x in point1_str.split(',')]
point2 = [float(x) for x in point2_str.split(',')]


distance = math.sqrt(sum([pow((a - b),2) for a, b in zip(point1, point2)]))


print("Euclidean distance :", distance)
