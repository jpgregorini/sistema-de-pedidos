from typing import Optional

from models.pedido import Pedido


class Entregador:
    def __init__(self, id: int, nome: str) -> None:
        self.id: int = id
        self.nome: str = nome
        self.status: str = "disponivel"
        self.pedido_atual: Optional[Pedido] = None

    def atribuir_pedido(self, pedido: Pedido) -> None:
        self.pedido_atual = pedido
        self.status = "em_entrega"
        pedido.status = "em_entrega"

    def liberar(self) -> Optional[Pedido]:
        pedido = self.pedido_atual
        self.pedido_atual = None
        self.status = "disponivel"
        return pedido

    def esta_disponivel(self) -> bool:
        return self.status == "disponivel"

    def __repr__(self) -> str:
        return f"Entregador({self.id}, {self.nome}, {self.status})"
