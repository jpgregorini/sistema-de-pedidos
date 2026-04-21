from typing import Any, List, Optional


class Pilha:
    def __init__(self) -> None:
        self._itens: List[Any] = []

    def push(self, item: Any) -> None:
        self._itens.append(item)

    def pop(self) -> Optional[Any]:
        if self.is_empty():
            return None
        return self._itens.pop()

    def peek(self) -> Optional[Any]:
        if self.is_empty():
            return None
        return self._itens[-1]

    def is_empty(self) -> bool:
        return len(self._itens) == 0

    def tamanho(self) -> int:
        return len(self._itens)

    def listar(self) -> List[Any]:
        return list(reversed(self._itens))
