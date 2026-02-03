# %%

import numpy as np

# ESTA LINHA PRECISA VIR ANTES DO IMPORT MXNET
np.bool = np.bool_
np.float = float  # O MXNet costuma pedir este também
np.int = int      # E este para evitar o próximo erro


    
# %%
def aplicar_observador_booleano(campo):
    """
    Usa máscaras booleanas do NumPy para detectar divergências 
    antes que o hiperplano suma no infinito numérico.
    """
    # Máscara para detectar valores que explodem (Infinito ou NaN)
    mask_explosao = np.isnan(campo) | np.isinf(campo) | (np.abs(campo) > 100.0)
    
    # Máscara para detectar o "fundo do poço" numérico (Singularidade de Ricci)
    mask_singularidade = (np.abs(campo) < 1e-6)
    
    # Fenômeno da Observação: Onde o campo diverge, fixamos na área de repouso
    campo[mask_explosao] = 0.5
    campo[mask_singularidade] = 1e-6
    
    return campo, mask_explosao.any()

def preparar_matriz_aimo(dim=82):
    # Inicializa o hiperplano fixo (área de repouso)
    return np.full((dim, dim), 0.5, dtype=np.float32)