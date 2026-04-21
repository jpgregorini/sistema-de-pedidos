from datetime import datetime
from typing import Optional, Tuple


class Pedido:
    _contador: int = 0

    def __init__(
        self,
        endereco: str,
        coordenadas: Optional[Tuple[float, float]] = None,
        prioridade: str = "normal",
    ) -> None:
        Pedido._contador += 1
        self.id: str = f"PED-{Pedido._contador:03d}"
        self.endereco: str = endereco
        self.coordenadas: Optional[Tuple[float, float]] = coordenadas
        self.horario: datetime = datetime.now()
        self.prioridade: str = prioridade
        self.status: str = "pendente"

    def __repr__(self) -> str:
        return f"Pedido({self.id}, {self.prioridade}, {self.status})"
