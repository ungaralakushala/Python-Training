# Perimeter of Rectangle
length = 30
width = 2
perimeter = 2 * (length + width)
print("Perimeter =", perimeter)

#Area of Traingle
base = 15
height = 25
area = 0.5 * base * height
print("Triangle Area =", area)

#Volume of Cube
side = 2
volume = side ** 3
print("Volume =", volume)

#Distance Between two Points
x1 = 2
y1 = 6
x2 = 3
y2 = 8
distance = ((x2-x1)**2 + (y2-y1)**2)**0.5
print("Distance =", distance)

#Points Placement
length = 95
distance = 4.3
count = 0
for point in range(1, int(length/distance)+1):
    position = point * distance
    print(position)
    count += 1
print("Total Points :", count)
print("End Value :", position)

#Mid Point Of Line
x1 = 2
y1 = 4
x2 = 8
y2 = 10
mx = (x1 + x2) / 2
my = (y1 + y2) / 2
print("Mid Point =", (mx, my))