valor_pedido = float(input("Digite o valor do pedido: R$"))
eh_membro_fidelidade = input("É membro do programa de fidelidade? (sim/não): ").lower() == 'sim'
taxa_entrega = 0

if valor_pedido < 10:
    taxa_entrega = 5
elif 10 <= valor_pedido < 20:
    taxa_entrega = 3
else:
    taxa_entrega = 0

if eh_membro_fidelidade:
    taxa_entrega = max(taxa_entrega - 2, 0)

print(f"A taxa de entrega é: R${taxa_entrega}")