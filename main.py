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
    print(f'array = {array[i]}', end='')
print()
for i in range(len(array2)):
    print(f'array2 = {array2[i]}', end='')
print()


summ = arr.summ_arrays(array, array2)
log.logger(arr.summ_arrays)
print('='*20)
print(f'Summ: {summ}')
