import sqlite3

caminho_banco = r"C:\Users\madut\Analytics_Projects\Projects\Bank-fraud-analysis\banco.db"
conexao = sqlite3.connect(caminho_banco)
cursor = conexao.cursor()

print("\n Top 5 clientes com maior renda:")
for nome, renda in cursor.execute("""
    SELECT nome, renda
    FROM clientes
    ORDER BY renda DESC
    LIMIT 5
"""):
    print(f" - {nome:<25} | R$ {renda:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))


print("\n Total de transações por cliente:")
for nome, total in cursor.execute("""
    SELECT c.nome, SUM(t.valor) AS total
    FROM clientes c
    JOIN transacoes t ON c.id = t.cliente_id
    GROUP BY c.nome
    ORDER BY total DESC
"""):
    status = "🟢 saldo positivo" if total >= 0 else "🔴 saldo negativo"
    print(f" - {nome:<25} | Total: R$ {total:,.2f} | {status}".replace(",", "X").replace(".", ",").replace("X", "."))


print("\n Transações suspeitas (valor acima de R$ 900):")
for id_, cliente_id, valor, tipo, data in cursor.execute("""
    SELECT id, cliente_id, valor, tipo, data
    FROM transacoes
    WHERE valor <= -900
    ORDER BY data
"""):
    sinal = "entrada" if valor > 0 else "saída"
    print(f" - ID {id_:<3} | Cliente #{cliente_id:<2} | {tipo:<15} | {sinal:<10} | R$ {valor:,.2f} | {data}".replace(",", "X").replace(".", ",").replace("X", "."))


print("\n Clientes com possíveis fraudes (3+ transações > R$800 no mesmo dia):")
cursor.execute('''
    SELECT c.nome, t.data, COUNT(*) AS qtd
    FROM transacoes t
    JOIN clientes c ON t.cliente_id = c.id
    WHERE ABS(t.valor) > 800
    GROUP BY c.nome, t.data
    HAVING qtd >= 3
    ORDER BY qtd DESC
''')

resultados = cursor.fetchall()
if resultados:
    for nome, data, qtd in resultados:
        print(f" - {nome:<25} | {data} | {qtd} transações suspeitas")
else:
    print("Nenhum cliente com padrão de fraude detectado.")


conexao.close()
