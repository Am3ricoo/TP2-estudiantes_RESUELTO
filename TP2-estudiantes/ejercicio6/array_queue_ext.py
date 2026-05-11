from typing import Iterator, TypeVar
from data_structures import ArrayQueue
from ejercicio6.array_queue_ext_abstract import ArrayQueueExtAbstract

T = TypeVar("T")

class ArrayQueueExt(ArrayQueue, ArrayQueueExtAbstract):

    def __init__(self):
        super().__init__()
    
    def __bool__(self) -> bool: 
        return not self.is_empty()

    def __iter__(self) -> Iterator[T]:
        for i in range(len(self)):
            index = (self._front + i) % len(self._data)
            yield self._data[index]

    def __contains__(self, item: object) -> bool:
        for elemento in self:
            if elemento == item:
                return True
        return False

    def reverse_upto(self, k: int) -> None: 
        if k < 0 or k > len(self):
            raise ValueError("k debe ser valido")

        lista_nueva=[]

        for _ in range(k):
            lista_nueva.append(self.dequeue())
        
        while lista_nueva:
            self.enqueue(lista_nueva.pop())
        
        for _ in range(len(self) - k):
            self.enqueue(self.dequeue())

    def intercalar(self, queue: ArrayQueue[T]) -> None:
        n = len(self)

        for _ in range(n):
            self.enqueue(self.dequeue())

            if queue:
                self.enqueue(queue.dequeue())