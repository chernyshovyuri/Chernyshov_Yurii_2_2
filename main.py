#2.2

import array_lib as arr
import random
import logger as log



numb_list = 5

left = 1
right = 50

array = [random.randint(left, right) for i in range(numb_list)]
array2 = [random.randint(left, right) for i in range(numb_list)]

for i in range(len(array)):
    print(array[i], end=" ")
print()

for i in range(len(array2)):
    print(array2[i], end=" ")
print()


rezult = arr.compare_arrays(array, array2)
log.logger(arr.compare_arrays)


if rezult is False:
    print("Массивы пустые или не равны")

else:
    rez1, rez2, rez3 = rezult



print("Есть элементы больше =", "Да" if rez1 else "Нет")
print("Есть элементы меньше =", "Да" if rez2 else "Нет")
print("Есть элементы равные =", "Да" if rez3 else "Нет")
