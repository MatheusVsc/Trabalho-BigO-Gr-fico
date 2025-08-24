import matplotlib.pyplot as plt
import numpy as np
import math

n = np.linspace(1, 20, 100)

O1 = [1 for _ in n]
Ologn = np.log2(n)
On = n
Onlogn = n * np.log2(n)
On2 = n**2
O2n = 2**n
Onf = [math.factorial(int(i)) if i < 10 else np.nan for i in n]

plt.figure(figsize=(12, 8))
plt.plot(n, O1, label="O(1)")
plt.plot(n, Ologn, label="O(log n)")
plt.plot(n, On, label="O(n)")
plt.plot(n, Onlogn, label="O(n log n)")
plt.plot(n, On2, label="O(n²)")
plt.plot(n, O2n, label="O(2ⁿ)")
plt.plot(n, Onf, label="O(n!)")

plt.ylim(0, 50)
plt.title("Gráficos de Complexidade Big-O")
plt.xlabel("n")
plt.ylabel("Passos")
plt.legend()
plt.grid(True)
plt.show()

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def busca_linear(arr, alvo):
    for i in range(len(arr)):
        if arr[i] == alvo:
            return i
    return -1

def busca_binaria(arr, alvo):
    inicio, fim = 0, len(arr) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if arr[meio] == alvo:
            return meio
        elif arr[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1

dados = [10, 3, 15, 7, 8, 23, 74, 18]
print("Lista original:", dados)

ordenada = bubble_sort(dados.copy())
print("Lista ordenada com Bubble Sort:", ordenada)

print("Busca Linear pelo número 23:", busca_linear(ordenada, 23))
print("Busca Binária pelo número 23:", busca_binaria(ordenada, 23))
