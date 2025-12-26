# Math formulas
 Библиотека математических формул для вычисления площади и периметра геометрических фигур
***
## Circle
### area (r)
```python
def area(r):
    return math.pi * r * r
```
Принимает радиус окружности: r, возвращает площадь окружности: math.pi * r * r\
**Примеры вызова функции:**
```cmd
3
>>> 28.274333882308138
```
### perimeter (r)
```python
def perimeter(r):
    return 2 * math.pi * r
```
Принимает радиус окружности: r, возвращает длину окружности: 2 * math.pi * r \
**Примеры вызова функции:**
```cmd
4
>>> 25.132741228718345
```
***
## Square
### area (a)
```python
def area(a):
    return a * a
```
Принимает сторону квадрата: а, возвращает площадь квадрата: а * а \
**Примеры вызова функции:**
```cmd
5
>>> 25
```
### perimeter (a)
```python
def perimeter(a):
    return 4 * a
```
Принимает сторону квадрата: а, возвращает периметр квадрата: 4 * а \
**Примеры вызова функции:**
```cmd 
10
>>> 40
```
***
## Rectangle
### area (a, b)
```python
def area(a, b):
    return a * b
```
Возвращает площадь прямоугольника со сторонами а и b \
        **Параметры:** \
            a(int или float): первая сторона прямоугольника \
            b(int или float): вторая сторона прямоугольника, перпендикулярная первой \
        **Возвращаемое значение:** \
            Произведение a и b \
**Примеры вызова функции:**
```cmd
2 5
>>> 10
```
### perimeter (a, b)
```python
def perimetr(a, b):
    return (a + b) * 2
```
Возвращает периметр прямоугольника со сторонами а и b \
        **Параметры**: \
            a(int или float): первая сторона прямоугольника \
            b(int или float): вторая сторона прямоугольника, перпендикулярная первой \
        **Возвращаемое значение**: \
            Удвоенная сумма a и b \
**Примеры вызова функции:**
```cmd
3 6
>>> 18
```
***
## Triangle
### area (a, h)
```python
def area(a, h):
    return a * h / 2
```
Возвращает площадь треугольника с основанием а и высотой h \
        **Параметры**: \
            a(int или float): основание треугольника \
            h(int или float): высота треугольника, прилежащая к основанию \
        **Возвращаемое значение**: \
            Произведение a и h, деленное на 2 \
**Примеры вызова функции:**
```cmd
5 17
>>> 42.5
```
### perimeter (a, b, c)
```python
def perimetr(a, b, c):
    return a + b + c
```
Возвращает периметр треугольника со сторонами a, b, c \
        **Параметры:** \
            a(int или float): первая сторона треугольника \
            b(int или float): вторая сторона треугольника \
            c(int или float): третья сторона треугольника \
        **Возвращаемое значение:** \
            Сумма a, b, c \
**Примеры вызова функции:**
```cmd
3 4 5
>>> 12
```
***
# История изменений
**HEAD -> new_features_501833**
- commit 6ad3a095c7818b6ff1df5a44e750d1359a9aa7a6 \
     Author: Nikita <nik207b@gmail.com> \
     Date:   Fri Sep 19 13:57:06 2025 +0300

> fix: correct calculation rectangle peremeter

- commit 68bb62cb07e50f40372b3d8a01bdc0ed1d39e4e4 \
     Author: Nikita <nik207b@gmail.com> \
     Date:   Fri Sep 19 13:55:19 2025 +0300

> new file rectangle.py


**main**
- commit 86edb1c3dd57fa9abc7ba2ec7052507938084727 (origin/release) \
     Author: Danny <bublikplushka@yandex.ru> \
     Date:   Mon Apr 19 15:15:14 2021 +0300

> L-05: Update Docs. Add user agreement info

- commit 438b89a1dfc58d90e9036fe431771427965cd1ff \
     Author: Danny <bublikplushka@yandex.ru> \
     Date:   Mon Apr 19 15:12:19 2021 +0300

> L-05: Add user agreement

- commit b5b0fae727ca72c317c383b39c0af73d6adcd81c (origin/develop) \
     Author: Daniil.K <dlkay@yandex.ru> \
     Date:   Tue Mar 30 18:02:23 2021 +0300

> L-04: Update docs for calculate.py

- commit d76db2ac7f69cc920ae2e6f669fb0671a7fa7d71 \
     Author: Daniil.K <dlkay@yandex.ru> \
     Date:   Tue Mar 30 17:57:42 2021 +0300

> L-04: Add calculate.py

- commit 51c40ebfd0e0b65f52fe5e54740cbb038e492db3 \
     Author: smartiqa <info@smartiqa.ru> \
     Date:   Fri Mar 26 14:52:26 2021 +0300

> L-04: Doc updated for triangle

- commit d080c7888b81955bad2ed78d58ad910526b5132a \
     Author: smartiqa <info@smartiqa.ru> \
     Date:   Fri Mar 26 14:48:39 2021 +0300

> L-04: Triangle added

- commit d078c8d9ee6155f3cb0e577d28d337b791de28e2 \
     Author: smartiqa <info@smartiqa.ru> \
     Date:   Thu Mar 4 14:55:29 2021 +0300

> L-03: Docs added

- commit 8ba9aeb3cea847b63a91ac378a2a6db758682460 \
     Author: smartiqa <info@smartiqa.ru> \
     Date:   Thu Mar 4 14:54:08 2021 +0300

> L-03: Circle and square added

- commit 6adb96248a4d00d3bea13bd95d78ef52352cd1b4 \
     Author: smartiqa <info@smartiqa.ru> \
     Date:   Thu Mar 4 14:55:29 2021 +0300

> L-03: Docs added

- commit 30494317cde4419be779c14306561e0eaa78b88b \
     Author: Daniil.K <dlkay@yandex.ru> \
     Date:   Tue Mar 30 17:36:09 2021 +0300

> L-04: Add rectangle.py