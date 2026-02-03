# %%
import numpy as np
import mxnet as mx
from mxnet import nd

# %%

def create_stable_hyperplane(dim=82):
    # Usamos float64 se houver necessidade de precisão crítica para Ricci
    ctx = mx.cpu()
    
    # Criando o campo base (Área de Repouso)
    # Inicializamos com um ruído de baixa amplitude ou uma constante central
    # para evitar a singularidade zero que quebra métricas diferenciais
    field = nd.full(shape=(1, 1, dim, dim), val=0.5, ctx=ctx)
    
    # Aplicando um "Bounding Box" numérico para o hiperplano
    # Isso evita que os valores fujam para o infinito durante a evolução
    field = nd.clip(field, 0.001, 0.999) 
    
    return field

# Salvar o estado inicial do campo como binário bruto para o openFrameworks
def save_field_state(field, filename="models/hyperplane_base.bin"):
    # Convertemos para numpy para garantir um binário puro (float32)
    binary_data = field.asnumpy().astype(np.float32)
    binary_data.tofile(filename)
    print(f"Hiperplano fixado e salvo em: {filename}")

if __name__ == "__main__":
    hyperplane = create_stable_hyperplane(82)
    save_field_state(hyperplane)
