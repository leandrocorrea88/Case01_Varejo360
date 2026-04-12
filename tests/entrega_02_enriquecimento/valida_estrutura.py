#%%
import pandas as pd

#%%
df = pd.read_csv("../../data/staging/entrega_02_enriquecimento/entrega_02_colaboradores_enriquecidos.csv")

df

# %%

# Validar os totais de lojas por cluster
df.groupby("sexo_colaborador").size()

# %%

# Conferir estrutura final da tabela
df.describe(include="all")
# %%
