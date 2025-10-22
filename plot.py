# Your first line of Python code
import matplotlib.pyplot as plt
import numpy as np

def F(x):
    return x ** 3 - x ** 2 #Кубическая функция
   
x = np.arange(1,25,1) #количество точек х
y = F(x) #значение у
 
plt.plot(x,y,color='black', marker='o', markersize=1) #Настройка внешнего вида графика
plt.xlabel('Ось х') #Подпись для оси х
plt.ylabel('Ось у') #Подпись для оси у
plt.title('Первый график') #Название графика
plt.show()