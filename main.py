import logger as log
import array_lib as arr
import random

array = 5
left = 1
right = 20

list = [random.randint(left, right) for i in range(array)]

summ = arr.sum_1d(list)
log.logger(arr.sum_1d)
print(f'Summa: {summ}')



import array_lib as arr
import random
import logger as log



numb_list = 5

left = 1
right = 50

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