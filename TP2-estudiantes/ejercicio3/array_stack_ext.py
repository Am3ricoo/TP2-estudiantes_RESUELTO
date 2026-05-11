from typing import Iterator, TypeVar
from data_structures import ArrayStack
from ejercicio3.array_stack_ext_abstract import ArrayStackExtAbstract

T = TypeVar("T")

class ArrayStackExt(ArrayStack, ArrayStackExtAbstract):

    def __init__(self, elems: list[T] | None = None) -> None:
        super().__init__()

        if elems is not None:
            for item in elems:
                self._data.append(item)
    
    def __bool__(self)-> bool:
        return not super().is_empty()
    
    def __iter__(self)-> Iterator[T]:
        for item in self._data:
            yield item

    def __contains__(self, item: object) -> bool:
        return item in self._data

    def __reversed__(self) -> Iterator[T]:
        for item in self._data[::-1]:
            yield item
        
    def remove_first(self) -> T: 
        if not self:
            raise IndexError("esta vacia")
        return self._data.pop(0)
    
    def remove_duplicates(self) -> None: 
        pila_nueva=[]

        for item in self._data:
            if item not in pila_nueva:
                pila_nueva.append(item)
        self._data= pila_nueva
    
    def __iadd__(self, other: ArrayStack[T]) -> None:
        for item in other:
            self._data.append(item)
        return (self)
        
    

                    

                
    
