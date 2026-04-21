from typing import Optional, Tuple

from sistema.gerenciador import GerenciadorEntregas


LARGURA_ENDERECO_FILA = 25
LARGURA_ENDERECO_HIST = 20


def _truncar(texto: str, limite: int) -> str:
    return texto if len(texto) <= limite else texto[: limite - 3] + "..."


def exibir_menu() -> None:
    print()
    print("===== SISTEMA DE ENTREGAS =====")
    print("1. Inserir novo pedido")
    print("2. Listar pedidos pendentes")
    print("3. Atribuir pedido a entregador disponível")
    print("4. Finalizar entrega")
    print("5. Consultar histórico de entregas")
    print("6. Listar entregadores")
    print("7. Sair")


def ler_prioridade() -> str:
    while True:
        valor = input("Prioridade (normal/alta): ").strip().lower()
        if valor in ("normal", "alta"):
            return valor
        print("⚠ Prioridade inválida. Digite 'normal' ou 'alta'.")


def ler_coordenadas() -> Optional[Tuple[float, float]]:
    entrada = input("Coordenadas (lat lon) [Enter para pular]: ").strip()
    if not entrada:
        return None
    partes = entrada.split()
    if len(partes) != 2:
        print("⚠ Formato inválido. Coordenadas ignoradas.")
        return None
    try:
        return float(partes[0]), float(partes[1])
    except ValueError:
        print("⚠ Valores numéricos inválidos. Coordenadas ignoradas.")
        return None


def inserir_pedido(gerenciador: GerenciadorEntregas) -> None:
    print("\n--- NOVO PEDIDO ---")
    endereco = input("Endereço: ").strip()
    if not endereco:
        print("⚠ Endereço não pode ser vazio.")
        return
    coordenadas = ler_coordenadas()
    prioridade = ler_prioridade()
    pedido = gerenciador.adicionar_pedido(endereco, coordenadas, prioridade)
    print(
        f"\n✓ Pedido {pedido.id} adicionado à fila com prioridade "
        f"{pedido.prioridade.upper()}."
    )


def listar_pedidos(gerenciador: GerenciadorEntregas) -> None:
    pedidos = gerenciador.listar_fila()
    total = len(pedidos)
    cabecalho = f"===== FILA DE PEDIDOS PENDENTES ({total}) ====="
    print()
    print(cabecalho)
    if total == 0:
        print("(fila vazia)")
    else:
        for i, p in enumerate(pedidos, start=1):
            endereco = _truncar(p.endereco, LARGURA_ENDERECO_FILA)
            print(
                f"[{i}] {p.id} | {p.prioridade.upper():<7}"
                f" | {endereco:<{LARGURA_ENDERECO_FILA}}"
                f" | {p.horario.strftime('%H:%M:%S')}"
            )
    print("=" * len(cabecalho))


def atribuir_pedido(gerenciador: GerenciadorEntregas) -> None:
    if not gerenciador.ha_pedidos_pendentes():
        print("\n⚠ Nenhum pedido na fila.")
        return
    if not gerenciador.ha_entregador_disponivel():
        print("\n⚠ Todos os entregadores estão em entrega.")
        return
    resultado = gerenciador.atribuir_proximo()
    assert resultado is not None  # validado pelas verificações acima
    pedido, entregador = resultado
    print(
        f"\n✓ Pedido {pedido.id} atribuído ao Entregador "
        f"{entregador.id} ({entregador.nome})."
    )


def finalizar_entrega(gerenciador: GerenciadorEntregas) -> None:
    em_entrega = gerenciador.entregadores_em_entrega()
    if not em_entrega:
        print("\n⚠ Nenhum entregador está em entrega no momento.")
        return
    print("\nEntregadores em entrega:")
    for i, e in enumerate(em_entrega, start=1):
        pedido_id = e.pedido_atual.id if e.pedido_atual else "-"
        print(f"[{i}] {e.nome:<7} → {pedido_id}")
    entrada = input("\nEscolha o número do entregador que finalizou: ").strip()
    try:
        indice = int(entrada) - 1
    except ValueError:
        print("⚠ Opção inválida.")
        return
    if indice < 0 or indice >= len(em_entrega):
        print("⚠ Opção inválida.")
        return
    entregador = em_entrega[indice]
    registro = gerenciador.finalizar_entrega(entregador)
    print(
        f"\n✓ Entrega do pedido {registro.pedido.id} finalizada por "
        f"{registro.entregador.nome}. Registrado no histórico."
    )


def listar_historico(gerenciador: GerenciadorEntregas) -> None:
    registros = gerenciador.listar_historico()
    if not registros:
        print("\n⚠ Nenhuma entrega realizada ainda.")
        return
    cabecalho = "===== HISTÓRICO DE ENTREGAS ====="
    print()
    print(cabecalho)
    for i, r in enumerate(registros, start=1):
        endereco = _truncar(r.pedido.endereco, LARGURA_ENDERECO_HIST)
        print(
            f"[{i}] {r.pedido.id} | {r.entregador.nome:<7}"
            f" | {endereco:<{LARGURA_ENDERECO_HIST}}"
            f" | Finalizado: {r.horario_fim.strftime('%H:%M:%S')}"
        )
    print("=" * len(cabecalho))


def listar_entregadores(gerenciador: GerenciadorEntregas) -> None:
    cabecalho = "===== ENTREGADORES ====="
    print()
    print(cabecalho)
    for e in gerenciador.listar_entregadores():
        if e.status == "em_entrega" and e.pedido_atual is not None:
            print(f"[{e.id}] {e.nome:<7} | EM ENTREGA → {e.pedido_atual.id}")
        else:
            print(f"[{e.id}] {e.nome:<7} | DISPONÍVEL")
    print("=" * len(cabecalho))


def main() -> None:
    gerenciador = GerenciadorEntregas()
    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção: ").strip()
        if opcao == "1":
            inserir_pedido(gerenciador)
        elif opcao == "2":
            listar_pedidos(gerenciador)
        elif opcao == "3":
            atribuir_pedido(gerenciador)
        elif opcao == "4":
            finalizar_entrega(gerenciador)
        elif opcao == "5":
            listar_historico(gerenciador)
        elif opcao == "6":
            listar_entregadores(gerenciador)
        elif opcao == "7":
            print("\nEncerrando sistema. Até logo")
            break
        else:
            print("\n⚠ Opção invalida.")


if __name__ == "__main__":
    main()
