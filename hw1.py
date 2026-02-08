class Node:
def init(self, data):
self.data = data
self.right = None   # بعد x (ستون)
self.down = None    # بعد y (سطر)
self.front = None   # بعد z (لایه)

class LinkedList3D:
def init(self):
self.head = None

# 1. ایجاد لیست از یک ماتریس سه‌بعدی
def build_from_3d_list(self, matrix):
if not matrix:
return

layers = len(matrix)
rows = len(matrix[0])
cols = len(matrix[0][0])

nodes = [[[Node(matrix[z][y][x]) for x in range(cols)]
for y in range(rows)]
for z in range(layers)]

for z in range(layers):
for y in range(rows):
for x in range(cols):
if x+1 < cols:
nodes[z][y][x].right = nodes[z][y][x+1]
if y+1 < rows:
nodes[z][y][x].down = nodes[z][y+1][x]
if z+1 < layers:
nodes[z][y][x].front = nodes[z+1][y][x]

self.head = nodes[0][0][0]

# 2. چاپ لیست
def display(self):
z = self.head
layer = 0
while z:
print(f"Layer {layer}:")
y = z
while y:
x = y
while x:
print(x.data, end=" ")
x = x.right
print()
y = y.down
print()
z = z.front
layer += 1

# 3. جستجو
def search(self, key):
z = self.head
while z:
y = z
while y:
x = y
while x:
if x.data == key:
return True
x = x.right
y = y.down
z = z.front
return False

# 4. شمارش کل گره‌ها
def count(self):
cnt = 0
z = self.head
while z:
y = z
while y:
x = y
while x:
cnt += 1
x = x.right
y = y.down
z = z.front
return cnt

# 5. بیشینه مقدار
def max_value(self):
mx = float('-inf')
z = self.head
while z:
y = z
while y:
x = y
while x:
mx = max(mx, x.data)
x = x.right
y = y.down
z = z.front
return mx

# 6. کمینه مقدار
def min_value(self):
mn = float('inf')
z = self.head
while z:
y = z
while y:
x = y
while x:
mn = min(mn, x.data)
x = x.right
y = y.down
z = z.front
return mn

# 7. جمع عناصر
def sum_all(self):
s = 0
z = self.head
while z:
y = z
while y:
x = y
while x:
s += x.data
x = x.right
y = y.down
z = z.front
return s

# 8. تعداد لایه‌ها
def layer_count(self):
c = 0
z = self.head
while z:
c += 1
z = z.front
return c

# 9. تعداد سطرها در یک لایه
def row_count(self):
if not self.head:
return 0
c = 0
y = self.head
while y:
c += 1
y = y.down
return c

# 10. تعداد ستون‌ها
def col_count(self):
if not self.head:
return 0
c = 0
x = self.head
while x:
c += 1
x = x.right
return c

# 11. بررسی خالی بودن
def is_empty(self):
return self.head is None

# 12. حذف کل لیست
def clear(self):
self.head = None

# 13. گرفتن مقدار در مختصات (x,y,z)
def get(self, x, y, z):
node = self.head
for _ in range(z):
node = node.front
for _ in range(y):
node = node.down
for _ in range(x):
node = node.right
return node.data

# 14. تغییر مقدار
def set(self, x, y, z, value):
node = self.head
for _ in range(z):
node = node.front
for _ in range(y):
node = node.down
for _ in range(x):
node = node.right
node.data = value

# 15. تبدیل به لیست سه‌بعدی پایتون
def to_list(self):
result = []
z = self.head
while z:
layer = []
y = z
while y:
row = []
x = y
while x:
row.append(x.data)
x = x.right
layer.append(row)
y = y.down
result.append(layer)
z = z.front
return result