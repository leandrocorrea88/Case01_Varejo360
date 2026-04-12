#%%
import pandas as pd

#%%
df = pd.read_csv("../../data/staging/entrega_01_clusters/entrega_01_lojas_clusterizadas.csv")

df

# %%

# Validar os totais de lojas por cluster
df.groupby("cluster").size()

# %%

# Conferir estrutura final da tabela
df.describe(include="all")
# %%
