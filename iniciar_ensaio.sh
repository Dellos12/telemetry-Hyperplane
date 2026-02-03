
#!/bin/bash

# --- CONFIGURAÇÃO DE AMBIENTE ---
PROJECT_ROOT=$(pwd)
MODELS_DIR="$PROJECT_ROOT/models"
BIN_FILE="$MODELS_DIR/hiperplano.bin"

echo "--- INICIANDO SISTEMA DE TELEMETRIA AIMO ---"

# 1. Preparar Diretórios e Permissões
mkdir -p "$MODELS_DIR"
touch "$BIN_FILE"
chmod 666 "$BIN_FILE"
chmod 666 "$BIN_FILE.md5" 2>/dev/null

# 2. Limpar Instâncias Anteriores (Evitar Placebo)
echo "Limpando processos antigos..."
pkill -f motor_fluido.py

# 3. Lançar o Motor Matemático em Background (Daemon)
echo "Lançando Motor de Dissipação (Background)..."
# O '>' joga os logs fora para destravar o terminal
python3 src/motor_fluido.py > /dev/null 2>&1 &

# 4. Aguardar o primeiro Checksum ser gerado
echo "Aguardando estabilização do campo..."
sleep 2

# 5. Executar a Telemetria Visual (openFrameworks)
if [ -f "$PROJECT_ROOT/telemetria/bin/telemetria" ]; then
    echo "Abrindo Hiperplano..."
    cd "$PROJECT_ROOT/telemetria/bin" && ./telemetria
else
    echo "Erro: Executável não encontrado em /telemetria/bin/"
    echo "Dica: Execute 'make' dentro da pasta telemetria primeiro."
fi