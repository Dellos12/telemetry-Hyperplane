
# %%

import numpy as np
# ESTA LINHA PRECISA VIR ANTES DO IMPORT MXNET
np.bool = np.bool_
np.float = float  # O MXNet costuma pedir este também
np.int = int      # E este para evitar o próximo erro

# %%
def calcular_massa_aritmetica(X, Y, t, equacao="x+2=5"):
    """
    Transforma equações em deformações de massa no hiperplano.
    """
    if equacao == "x+2=5":
        solucao_x = 3.0
        # Distância Euclidiana até o ponto de solução
        distancia = np.sqrt((X - solucao_x)**2 + Y**2)
        
        # O "Poço de Gravidade" da solução
        vale = -1.2 * np.exp(-distancia**2 / 0.5) 
        
        # Ondas de propagação da lógica
        vibracao = 0.15 * np.sin(distancia * 3.0 - t)
        
        return vale + vibracao
    
    # Caso base: Repouso absoluto
    return np.zeros_like(X)

def aplicar_patch_booleano(campo):
    """Garante que a contagem não fere os limites do campo real"""
    return np.clip(campo, -0.5, 0.5) + 0.5