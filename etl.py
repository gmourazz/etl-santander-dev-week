import pandas as pd

# ================== EXTRAÇÃO ======================
df = pd.read_csv("data/usuarios.csv")

# ================= TRANSFORMAÇÃO ==================
def gerar_mensagem(nome):
    return f"Olá {nome}, aproveite as novidades exclusivas da Santander Dev Week!"

df["mensagem"] = df["nome"].apply(gerar_mensagem)

# ================= CARREGAMENTO ===================
df.to_csv("data/mensagens_geradas.csv", index=False)

print("ETL concluído com sucesso!")
