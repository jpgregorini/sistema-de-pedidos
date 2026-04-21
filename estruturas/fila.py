from typing import Any, List, Optional


class Fila:
    def __init__(self) -> None:
        self._itens: List[Any] = []

    def enqueue(self, pedido: Any) -> None:
        prioridade = getattr(pedido, "prioridade", "normal")
        if prioridade == "alta":
            indice = 0
            for i, existente in enumerate(self._itens):
                if getattr(existente, "prioridade", "normal") == "alta":
                    indice = i + 1
                else:
                    break
            self._itens.insert(indice, pedido)
        else:
            self._itens.append(pedido)

    def dequeue(self) -> Optional[Any]:
        if self.is_empty():
            return None
        return self._itens.pop(0)

    def peek(self) -> Optional[Any]:
        if self.is_empty():
            return None
        return self._itens[0]

    def is_empty(self) -> bool:
        return len(self._itens) == 0

    def tamanho(self) -> int:
        return len(self._itens)

    def listar(self) -> List[Any]:
        return list(self._itens)
