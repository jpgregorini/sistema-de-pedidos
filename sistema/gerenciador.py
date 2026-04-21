from datetime import datetime
from typing import List, Optional, Tuple

from estruturas.fila import Fila
from estruturas.pilha import Pilha
from models.entregador import Entregador
from models.pedido import Pedido


class RegistroEntrega:
    def __init__(self, pedido: Pedido, entregador: Entregador) -> None:
        self.pedido: Pedido = pedido
        self.entregador: Entregador = entregador
        self.horario_fim: datetime = datetime.now()

    def __repr__(self) -> str:
        return f"RegistroEntrega({self.pedido.id}, {self.entregador.nome})"


class GerenciadorEntregas:
    def __init__(self) -> None:
        self.fila_pedidos: Fila = Fila()
        self.historico: Pilha = Pilha()
        self.entregadores: List[Entregador] = [
            Entregador(1, "Carlos"),
            Entregador(2, "Ana"),
            Entregador(3, "Bruno"),
        ]

    def adicionar_pedido(
        self,
        endereco: str,
        coordenadas: Optional[Tuple[float, float]],
        prioridade: str,
    ) -> Pedido:
        pedido = Pedido(endereco, coordenadas, prioridade)
        self.fila_pedidos.enqueue(pedido)
        return pedido

    def listar_fila(self) -> List[Pedido]:
        return self.fila_pedidos.listar()

    def tamanho_fila(self) -> int:
        return self.fila_pedidos.tamanho()

    def ha_pedidos_pendentes(self) -> bool:
        return not self.fila_pedidos.is_empty()

    def _primeiro_disponivel(self) -> Optional[Entregador]:
        for entregador in sorted(self.entregadores, key=lambda e: e.id):
            if entregador.esta_disponivel():
                return entregador
        return None

    def ha_entregador_disponivel(self) -> bool:
        return self._primeiro_disponivel() is not None

    def atribuir_proximo(self) -> Optional[Tuple[Pedido, Entregador]]:
        if self.fila_pedidos.is_empty():
            return None
        entregador = self._primeiro_disponivel()
        if entregador is None:
            return None
        pedido = self.fila_pedidos.dequeue()
        entregador.atribuir_pedido(pedido)
        return pedido, entregador

    def entregadores_em_entrega(self) -> List[Entregador]:
        return [e for e in self.entregadores if e.status == "em_entrega"]

    def finalizar_entrega(self, entregador: Entregador) -> RegistroEntrega:
        pedido = entregador.liberar()
        if pedido is None:
            raise ValueError("Entregador não possui pedido em andamento.")
        pedido.status = "entregue"
        registro = RegistroEntrega(pedido, entregador)
        self.historico.push(registro)
        return registro

    def listar_historico(self) -> List[RegistroEntrega]:
        return self.historico.listar()

    def listar_entregadores(self) -> List[Entregador]:
        return list(self.entregadores)
