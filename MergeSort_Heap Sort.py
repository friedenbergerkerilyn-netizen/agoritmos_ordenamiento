def merge_sort(arr: list) -> list:
    """Ordena una lista usando Merge Sort (retorna una nueva lista ordenada)."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    result = []
    i = j = 0

    # El operador '<=' garantiza la estabilidad del algoritmo
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def heap_sort(arr: list) -> list:
    """Ordena una lista in-place usando Heap Sort (Max-Heap)."""
    n = len(arr)

    # 1. Construir el Max-Heap reorganizando desde el último nodo no hoja
    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i)

    # 2. Extraer el máximo (raíz) uno por uno y restaurar la propiedad del heap
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _heapify(arr, i, 0)

    return arr


def _heapify(arr: list, heap_size: int, root_idx: int) -> None:
    largest = root_idx
    left = 2 * root_idx + 1
    right = 2 * root_idx + 2

    if left < heap_size and arr[left] > arr[largest]:
        largest = left

    if right < heap_size and arr[right] > arr[largest]:
        largest = right

    if largest != root_idx:
        arr[root_idx], arr[largest] = arr[largest], arr[root_idx]
        _heapify(arr, heap_size, largest)


if __name__ == "__main__":
    datos = [38, 27, 43, 3, 9, 82, 10]
    print("Original:  ", datos)
    print("Merge Sort:", merge_sort(datos))
    print("Heap Sort: ", heap_sort(datos.copy()))

    #Tabla comparativa
# #Propiedad,        Merge Sort,           Heap Sort
#Paradigma,           Divide y vencerás,   Selección mediante montículo binario
#Mejor caso,          O(nlogn),            O(nlogn)
#Caso promedio,       O(nlogn),            O(nlogn)
#Peor caso,           O(nlogn),            O(nlogn)
#Espacio auxiliar,    O(n),                O(1)(in-place)
#Estabilidad,         Estable,             Inestable
#Adaptabilidad,       No adaptable,        No adaptable
#Localidad de caché,  Alta (acceso secuencial),   Baja (saltos entre índices padre-hijo)