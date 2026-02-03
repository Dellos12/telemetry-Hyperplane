# %%
import numpy as np
# ESTA LINHA PRECISA VIR ANTES DO IMPORT MXNET
np.bool = np.bool_
np.float = float  # O MXNet costuma pedir este também
np.int = int      # E este para evitar o próximo erro
import os
import time
import hashlib
from pathlib import Path
from geometria_massa import calcular_massa_aritmetica, aplicar_patch_booleano


# %%
# Caminhos Absolutos
raiz = Path(__file__).resolve().parent.parent
models_dir = raiz / "models"
models_dir.mkdir(exist_ok=True)
bin_path = str(models_dir / "hiperplano.bin")
md5_path = bin_path + ".md5"

def salvar_com_checksum(campo, path):
    # 1. Grava o binário de forma atômica
    with open(path, "wb") as f:
        f.write(campo.tobytes())
        f.flush()
        os.fsync(f.fileno())
    
    # 2. Gera o Hash MD5 para integridade
    hash_md5 = hashlib.md5(campo.tobytes()).hexdigest()
    with open(path + ".md5", "w") as f:
        f.write(hash_md5)

if __name__ == "__main__":
    dim = 82
    X, Y = np.meshgrid(np.linspace(-5, 5, dim), np.linspace(-5, 5, dim))
    t = 0
    print(f"Motor com Checksum Ativo: {bin_path}")
    
    try:
        while True:
            massa = calcular_massa_aritmetica(X, Y, t, equacao="x+2=5")
            campo = aplicar_patch_booleano(massa).astype(np.float32)
            
            salvar_com_checksum(campo, bin_path)
            
            t += 0.07
            time.sleep(0.03)
    except KeyboardInterrupt:
        print("\nMotor suspenso.")