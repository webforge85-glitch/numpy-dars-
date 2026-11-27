#Numpy python
"""
import numpy as np
a = np.array([10,20,30,25])
print("Mean:", np.mean(a))
print("Sum:", np.sum(a))
print("Min:", np.min(a))
print("Max:", np.sum(a))
"""
"""
import numpy as np
a = np.array([12,24,36,48])
print(a.shape)
print(a.ndim)
"""
"""
import numpy as np
a = np.array([
    [12,2,3,4],
    [23,3,4,4]
])
print(a.ndim)
print(a.shape)
"""
"""
import numpy as np
a = np.array([
    [12,33,44],
    [22,33,44],
    [22,44,55],
    [22,45,55]
])
print(a.shape)#4сатру 3сутун
print(a.ndim)#Сатру сутун яьне аз 2 андоза иборат аст.
"""
"""
import numpy as np 
a = np.array([10,20,30,40])

print(a[0])
print(a[1])
print(a[2])
"""
"""
import numpy as np
a = np.ones([2,3])
print(a)
"""

"""
import numpy as np
a = np.array([
    [12,30],
    [22,33],
    [34,22]
])
print(a[1,1])
"""
"""
import numpy as np
a = np.array([10,20,30,40])
print(a[1:3])
"""
"""
import numpy as np  
a = np.array([10,23,4,54,56,79,345,2,679,])
print(a.shape)
print(np.sum(a))
print(a.ndim)
"""
"""
import numpy as np
scores = ([45, 80, 90, 60, 75])

print("Балантарин", np.max(scores))
print("Миена", np.mean(scores))
print("Хурдтарин", np.min(scores))
print("ХАмаги", np.sum(scores))
"""
"""
import numpy as np
scores = np.array([
    [80,90,70],
    [60,75,85],
    [90,95,100]
])
print("Сумма", np.sum(scores, axis=0))
print("сумма", np.sum(scores, axis=1))
"""
"""
import numpy as np
numbers = np.array([45,13,44,55,20,5,2])
print(np.sort(numbers))
"""
"""
import numpy as np
numbers = ([50, 10, 30, 20])
print(np.argsort(numbers))
"""
"""
import numpy as np
scores = np.array([30,20,50,60,40,80])

print("Индексхо", np.argsort(scores))
print("Бахохо", np.sort(scores))
print("Бахои тартибшуда", scores[np.argsort(scores)])
"""
"""
import numpy as np
matrix = np.array([[10,20], [40,50]])
print(matrix.shape)             # (2, 2)
print(matrix.T)                 # Transpose
print(matrix @ matrix)           # Matrix multiplication
print(np.linalg.det(matrix))    # Determinant
"""
#Indexing and filtering
"""

import numpy as np
a = np.array([10,25,30,37])
print(a[a < 11])
"""
# Reshaping
"""
import numpy as np
a = np.arange(9)
matrix = a.reshape(3,3)
print(matrix)
print(matrix.flatten())

"""
"""
np.zeros((2, 3))               # Нолҳо
np.ones((3, 2))                # Якҳо
np.full((2, 2), 7)             # 7-ҳои пурра
np.eye(3)                      # Матритсаи якӣ
np.arange(0, 10, 2)            # 0, 2, 4, 6, 8
np.linspace(0, 1, 5)           # 5 адади баробари байни 0 ва 1
np.random.rand(2, 3)           # Ададҳои тасодуфии 0 то 1
"""
"""
a = np.array([[10, 20, 30],
              [40, 50, 60]])

print(a[0, 1])       # 20
print(a[:, 1])       # [20 50]
print(a[1, :])       # [40 50 60]
print(a[0:2, 1:])    # [20 30], [50 60]
"""
"""
import numpy as np
a = np.array([
    [12,33,44],
    [22,33,44],
    [22,44,55],
    [22,45,55]
])
print(a.shape)
"""
"""
import numpy as np
scores = np.array([[55,67,78,54,90],
                   [75,85,80,100,70],
                   [90,80,85,60,90]
                   ])
print("Холи Абубакр:", scores[0])
print("Холи Олимхуча", scores[1])
print("Холи Чалолиддин", scores[2,2])

print("Холхои умумии донишчуен:", scores.sum(axis=1))
"""
"""
import numpy as np

# Массиви 2D (3 сатр, 2 сутун): [синну сол, маош]
data = np.array([[25, 3000], [30, 4500], [22, 2500]])
mask = data[:, 1] > 2800
filtered_data = data[mask]
print(data.shape)  # Натиҷа: (3, 2) -> барои AI ин муҳимтарин санҷиш аст!
print(filtered_data)
"""

"""
import numpy as np

a = ([[10,30,40],
      [45,33,55]])
b = ([[30,44,55],
      [33,44,77]])
print(np.add(a,b))

"""

"""
import numpy as np
a = np.array([19,33,90,10,4,7,45,77,1])
print(np.sort(a))
print(np.argsort(a))
"""
"""
import numpy as np

a = np.array([[1, 2], 
              [3, 4]]) # 2 сатр, 2 сутун

b = np.array([[5, 6]]) # 1 сатр, 2 сутун

# Якҷоя кардан аз боло ба поён
natija = np.vstack((a, b))
print(natija)
"""
"""
import numpy as np
a = np.array([[1, 2], 
              [3, 4]]) # 2 сатр, 2 сутун

c = np.array([[7], 
              [8]])    # 2 сатр, 1 сутун

# Якҷоя кардан паҳлу ба паҳлу
natija = np.hstack((a, c))
print(natija)
"""
"""
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

np.hstack((x, y)) # Натиҷа: [1 2 3 4 5 6] (як сатри дароз мешавад)
np.vstack((x, y)) # Натиҷа: [[1 2 3], [4 5 6]] (матритсаи 2x3 мешавад)
"""
"""
import numpy as np

# Массиви баҳоҳои донишҷӯён
bahoho = np.array()

# 1. Санҷиши шарт (ба мо True ва False медиҳад)
print(bahoho >= 80) 
# Натиҷа: [False  True  True False  True False]

# 2. Филтр кардан (танҳо баҳоҳои 80 ва аз он баландро мегирем)
alochiyon = bahoho[bahoho >= 80]
print(alochiyon) 
# Натиҷа: [85 92 88]
"""
"""
# Баҳоҳои байни 60 ва 90
miyona = bahoho[(bahoho > 60) & (bahoho < 90)]
print(miyona) # Натиҷа: [85 74 88]
"""
