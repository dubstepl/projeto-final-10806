#!/bin/bash

# =========================================================
# pipeline.sh
# Pipeline ETL: taxa de câmbio EUR->USD + citação do dia
# UFCD 10806
# =========================================================

LOG_FILE="relatorio.log"

# 1. Definir o cabeçalho -----------------------------------
echo "=== Relatório gerado a: $(date '+%Y-%m-%d %H:%M:%S') ===" >> "$LOG_FILE"

# 2. Consumo de API (Frankfurter) --------------------------
RESPOSTA_API=$(curl -sL "https://api.frankfurter.app/latest?from=EUR&to=USD")

# 3. Filtragem de JSON com jq -------------------------------
CAMBIO_USD=$(echo "$RESPOSTA_API" | jq '.rates.USD')

# 4. Execução do script Python -----------------------------
CITACAO=$(python scraper.py)

# 5. Escrita no ficheiro (append, nunca sobrescrever) ------
{
    echo "Câmbio EUR para USD: $CAMBIO_USD"
    echo ""
    echo "Citação do dia: $CITACAO"
    echo "-----------------------------------------------"
} >>> "$LOG_FILE"

echo "Pipeline concluído. Ver $LOG_FILE"
