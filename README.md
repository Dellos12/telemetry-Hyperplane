
 Ricci-AIMO-Hyperplane

Este projeto implementa um motor de **Telemetria de Geometria da Informação** para ensaios de Deep Learning aplicados à competição **AIMO (Kaggle)**.

## 🧠 Conceito: O Fenômeno da Observação
O sistema utiliza o desacoplamento entre o **Tempo de Cálculo (Python/MXNet)** e o **Tempo de Percepção (openFrameworks)** através de um snapshot binário validado por um **Industrial Seal (MD5 Checksum)**. Isso garante que a contagem matemática não corrompa a realidade contínua do campo.

## 🛠️ Tecnologias
- **WSL2 (Ubuntu 24.04):** Ambiente de execução.
- **MXNet:** Motor de tensores e Autograd.
- **openFrameworks (C++):** Renderização 3D e Telemetria via Reverb Assíncrono.
- **NumPy:** Patch booleano para ancoragem do hiperplano (evitando o infinito numérico).

## 🚀 Como Executar
Dê permissão e execute o maestro do sistema:
```bash
chmod +x iniciar_ensaio.sh
./iniciar_ensaio.sh