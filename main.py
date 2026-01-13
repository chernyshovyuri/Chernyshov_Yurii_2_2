import logger as log
import array_lib as arr
import random


array = 5
left = 1
right = 50
numb_list = 5

list = [random.randint(left, right) for i in range(array)]

summ = arr.sum_1d(list)
log.logger(arr.sum_1d)
print(f'Summa: {summ}')


array = [random.randint(left, right) for i in range(numb_list)]
array2 = [random.randint(left, right) for i in range(numb_list)]

for i in range(len(array)):

    print(f'array={array[i]}', end=" ")
print()

for i in range(len(array2)):
    print(f'array2={array2[i]}', end=" ")
print()


diff = arr.diff_arrays(array, array2)
log.logger(arr.diff_arrays)

print(f'diff = {diff}')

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

left = 1
right = 50

array = [random.randint(left, right) for i in range(numb_list)]
array2 = [random.randint(left, right) for i in range(numb_list)]

for i in range(len(array)):
    print(f'array = {array[i]}', end='')
print()
for i in range(len(array2)):
    print(f'array2 = {array2[i]}', end='')
print()


summ = arr.summ_arrays(array, array2)
log.logger(arr.summ_arrays)
print('='*20)
print(f'Summ: {summ}')
