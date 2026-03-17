import pandas as pd
import os
import shutil  # Biblioteca para manipular pastas e arquivos

def extrair_txt(caminho_completo, filename, pasta_destino):
    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)

    df = pd.read_csv(
        caminho_completo, 
        sep=r'\s+', 
        skiprows=4, 
        header=None, 
        engine='python'
    )

    df = df.iloc[:, :7]
    df.columns = ['Dia', 'Hora', '15_min', '01_h', '04_h', '24_h', '96_h']
    df = df[df['Dia'].str.contains('/', na=False)]

    # Salva dentro da pasta temporária
    caminho_saida = os.path.join(pasta_destino, filename.replace('.txt', '.csv'))
    df.to_csv(caminho_saida, index=False, sep=';', encoding='utf-8-sig')
    return df

def criar_csv_completo(pasta_origem, nome_arquivo_saida):
    arquivos_csv = [f for f in os.listdir(pasta_origem) if f.endswith('.csv')]
    lista_dfs = []

    for arquivo in arquivos_csv:
        caminho_arquivo = os.path.join(pasta_origem, arquivo)
        df_temp = pd.read_csv(caminho_arquivo, sep=';', encoding='utf-8-sig')
        
        nome_local = arquivo.split('2')[0]
        df_temp['local'] = nome_local
        lista_dfs.append(df_temp)

    if lista_dfs:
        df_completo = pd.concat(lista_dfs, ignore_index=True)
        df_completo.to_csv(nome_arquivo_saida, index=False, sep=';', encoding='utf-8-sig')
        print(f"Arquivo final '{nome_arquivo_saida}' gerado com sucesso!")
        return df_completo
    return None

# --- FLUXO PRINCIPAL ---
diretorio_entrada = 'DadosPluviometricos/'
pasta_temporaria = 'dados_chuva'
arquivo_final = 'chuva_completa.csv'

if os.path.exists(diretorio_entrada):
    # 1. Processa os arquivos individuais
    for filename in os.listdir(diretorio_entrada):
        if filename.endswith('.txt'):
            caminho_txt = os.path.join(diretorio_entrada, filename)
            extrair_txt(caminho_txt, filename, pasta_temporaria)
    
    # 2. Consolida tudo no CSV final
    if os.path.exists(pasta_temporaria):
        criar_csv_completo(pasta_temporaria, arquivo_final)
        
        # 3. DELEÇÃO DA PASTA TEMPORÁRIA
        try:
            shutil.rmtree(pasta_temporaria)
            print(f"Diretório temporário '{pasta_temporaria}' removido com sucesso.")
        except Exception as e:
            print(f"Erro ao deletar a pasta: {e}")
else:
    print(f"Erro: A pasta {diretorio_entrada} não existe.")
