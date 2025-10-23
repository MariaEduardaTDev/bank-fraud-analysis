import sqlite3
from faker import Faker
import random

fake = Faker('pt_BR')
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

# Inserir clientes falsos
for _ in range(10):
    nome = fake.name()
    cpf = fake.cpf()
    renda = round(random.uniform(1500,20000), 2)
    cursor.execute("INSERT INTO clientes (nome, cpf, renda) VALUES (?, ?, ?)", (nome, cpf, renda))

# Inserir transações
for cliente_id in range(1, 11):
    for _ in range(10):
        valor = round(random.uniform(-1000, 1000), 2)
        tipo = random.choice(["compra", "saque", "transferencia", "deposito"])
        data = fake.date_this_year().isoformat()
        cursor.execute("INSERT INTO transacoes (cliente_id, valor, tipo, data) VALUES (?, ?, ?, ?)", (cliente_id, valor, tipo, data))

conexao.commit()
conexao.close()

print("Dados inseridos com sucesso!")