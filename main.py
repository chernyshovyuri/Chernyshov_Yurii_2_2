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



