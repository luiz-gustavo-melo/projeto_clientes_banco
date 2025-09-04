from zipfile import ZipFile
import shutil
from pathlib import Path

# Caminho da pasta atual
pasta_atual = Path(__file__).parent
print(f'Pasta atual: {pasta_atual}')

# Descompacta o arquivo
with ZipFile(pasta_atual / 'archive.zip', 'r') as zip_object:
    zip_object.extractall(pasta_atual)
    nome_arquivo = zip_object.namelist()[0]  # Nome real do arquivo extraído

# Caminhos completos
caminho_arquivo = pasta_atual / nome_arquivo
print(f'Caminho_arquivo: {caminho_arquivo}')
pasta_destino = pasta_atual.parents[1] / '02_processed_data'  # pasta fora da raw
print(f'Pasta_destino: {pasta_destino}')
caminho_destino = pasta_destino / nome_arquivo
print(f'Caminho_destino: {caminho_destino}')

# Garante que a pasta de destino existe
pasta_destino.mkdir(exist_ok=True)

# Move o arquivo
shutil.move(str(caminho_arquivo), str(caminho_destino))

print(f"Arquivo movido para: {caminho_destino}")