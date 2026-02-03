# %%
import numpy as np
# ESTA LINHA PRECISA VIR ANTES DO IMPORT MXNET
np.bool = np.bool_
np.float = float  # O MXNet costuma pedir este também
np.int = int      # E este para evitar o próximo erro
import os
import mxnet as mx
from mxnet import nd, autograd, gluon
from pathlib import Path
from pythonosc import udp_client
from logic_rules import aplicar_observador_booleano, preparar_matriz_aimo

# %%

# --- IMPORTAÇÃO DA LOGICA DO OBSERVADOR ---
try:
    from logic_rules import aplicar_observador_booleano, preparar_matriz_aimo
except ImportError:
    # Fallback caso o script seja executado de locais diferentes
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__)))
    from logic_rules import aplicar_observador_booleano, preparar_matriz_aimo

# %%
# --- CONFIGURAÇÃO DE CAMINHOS ---
root_dir = Path(__file__).resolve().parent.parent
models_dir = root_dir / "models"
models_dir.mkdir(parents=True, exist_ok=True)
bin_path = str(models_dir / "hiperplano.bin")

# --- CONFIGURAÇÃO ---
osc_client = udp_client.SimpleUDPClient("127.0.0.1", 12345)
ctx = mx.cpu()

# Rede para perturbação do campo
net = gluon.nn.Sequential()
net.add(gluon.nn.Dense(82, activation='tanh'))
net.initialize(mx.init.Xavier(), ctx=ctx)

# Início na Área de Repouso
campo_nd = nd.array(preparar_matriz_aimo(82), ctx=ctx)

def treinar_passo(ciclo):
    global campo_nd
    campo_nd.attach_grad()
    
    with autograd.record():
        # Evolução: O campo interage com a rede
        # Adicionamos uma pequena variação para o snapshot não ficar estático
        ruido = nd.random.normal(0, 0.02, shape=(82, 82), ctx=ctx)
        output = net(campo_nd + ruido)
        perda = nd.sum(nd.abs(output - 0.5))

    perda.backward()
    
    # Simulação de Fluxo: Atualiza o campo
    campo_nd = campo_nd - 0.05 * campo_nd.grad
    
    # --- FILTRO BOOLEANO (PATCH NUMPY) ---
    campo_np = campo_nd.asnumpy()
    campo_limpo, houve_correcao = aplicar_observador_booleano(campo_np)
    
    # --- GRAVAR SNAPSHOT BINÁRIO ---
    campo_limpo.tofile(bin_path)
    
    # Telemetria OSC
    osc_client.send_message("/telemetria/estabilidade", float(campo_limpo.mean()))
    if houve_correcao:
        osc_client.send_message("/aviso/observador", True)

    # Realimenta
    campo_nd = nd.array(campo_limpo, ctx=ctx)

if __name__ == "__main__":
    print("Motor em execução. Gerando snapshots dinâmicos...")
    import time
    try:
        while True: # Loop contínuo para telemetria em tempo real
            treinar_passo(time.time())
            time.sleep(0.05) # ~20 FPS de atualização no binário
    except KeyboardInterrupt:
        print("Finalizado pelo usuário.")