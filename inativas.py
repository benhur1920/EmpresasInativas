import pandas as pd
import numpy as np
import re

# Pegar o arquivo de empresas ativas no portal da Prefeitura
def entrada_de_dados():
    mensagem('Inciando leitura dos dados')
    #Ler a Url
    url = 'http://dados.recife.pe.gov.br/dataset/eb9b8a72-6e51-4da2-bc2b-9d83e1f198b9/resource/edc40277-c83f-4fa3-bfa5-1b85881921d8/download/empresasinativender.csv'
    # Criar o dataFrame 
    try:
        dados = pd.read_csv(url, sep=';', encoding='utf-8', low_memory=False)
        mensagem('Dados lidos corretamente')
    except Exception as e:
        mensagem(f"Erro ao ler a URL: {e}")
        return None
    return dados


def criar_coluna_nome_grupo_atividade_economica(dados):
    mensagem('Iniciando tratamento dos dados')
    substituicoes = {"CONSERVAÇÃO E LIMPEZA": "Serviços",
                    "OUTRAS ATIVIDADES VAREJISTAS": "Comércio",
                    "ELETRODOMESTICO, VEICULO, PECAS E ACESSORIOS": "Comércio",
                    "SERVICOS PUBLICOS, COMUNITARIOS E SOCIAIS": "Serviços",
                    "SERVICOS DE INFORMATICA": "Serviços",
                    "GUARDA E LOCACAO DE BENS MOVEIS": "Serviços",
                    "FOTOGRAFICO, CINEMATOGRAFICO, REPROGRAFICO": "Serviços",
                    "SUPERMERCADOS E LOJAS DE DEPARTAMENTOS": "Comércio",
                    "TRANSPORTE E COMUNICACAO": "Serviços",
                    "ANALISE, PESQUISA DE MERCADO E PUBLICIDADE": "Serviços",
                    "EDUCACAO": "Serviços",
                    "REPRESENTACAO, AGENCIAMENTO, CORRETAGEM": "Serviços",
                    "SAUDE": "Serviços",
                    "INSTALACAO, COLOCACAO E MONTAGEM": "Serviços",
                    "COMERCIO ATACADISTA": "Comércio",
                    "INDUSTRIA GERAL": "Indústria",
                    "OUTROS SERVICOS": "Serviços",
                    "BELEZA E HIGIENE PESSOAL": "Serviços",
                    "CONSTRUCAO CIVIL": "Construção Civil",
                    "ATIVIDADES AGROPECUARIAS E EXTRATIVAS": "Agropecuária",
                    "INSTITUICOES FINANCEIRAS E SECURITARIAS": "Serviços",
                    "JURIDICO, ECONOMICO E TECNICO ADMINISTRATIVO": "Serviços",
                    "TECNICO-CIENTIFICO": "Serviços",
                    "FORNECIMENTO DE MAO-DE-OBRA": "Serviços",
                    "TURISMO, HOSPEDAGEM E ASSEMELHADOS": "Serviços",
                    "CONTABILIDADE, CONSULTORIA E ASSESSORIA": "Serviços",
                    "DIVERSOES PUBLICAS": "Serviços",
                    "SERVICOS FUNERARIOS": "Serviços",
                    "VETERINARIO E SIMILARES": "Serviços"}
    # Aplique as substituições na coluna 'nome_grupo' e armazene o resultado na nova coluna 'Grupo'
    dados['Grupo'] = dados['nome_grupo'].replace(substituicoes)
    return dados

def converter_as_colunas_de_data_para_o_tipo_datetime(dados):
    dados['data_abertura_empresa'] = pd.to_datetime(dados['data_abertura_empresa'], format='%Y-%m-%d', errors='coerce')
    dados['data_encerramento'] = pd.to_datetime(dados['data_encerramento'], format='%Y-%m-%d', errors='coerce')
    return dados

def calcular_tempo_que_a_empresa_ficou_aberta_em_dias_meses_e_anos(dados):
    dados['dias_aberta'] = (dados['data_encerramento'] - dados['data_abertura_empresa']).dt.days
    return dados

def calcular_diferença_em_anos_e_meses(dados):
    dados['anos_aberta'] = dados['data_encerramento'].dt.year - dados['data_abertura_empresa'].dt.year
    dados['meses_aberta'] = (dados['data_encerramento'].dt.year - dados['data_abertura_empresa'].dt.year) * 12 + (dados['data_encerramento'].dt.month - dados['data_abertura_empresa'].dt.month)
    return dados

def tranformar_valores_Nan_nas_latitude_e_longitude_em_0(dados):
    dados[['latitude', 'longitude']] = dados[['latitude', 'longitude']].fillna('')
    return dados


def alterar_o_nome_do_bairro(dados):
    dados['nome_bairro'] = dados['nome_bairro'].replace('Alto do Mandu   Sitio Grande', 'Alto do Mandu')
    dados['nome_bairro'] = dados['nome_bairro'].replace('Sitio dos Pintos   Sao Bras', 'Sitio dos Pintos')
    dados['nome_bairro'] = dados['nome_bairro'].replace('Cohab   Ibura de Cima', 'Cohab')
    return dados

def Substituir_ponto_decimal_por_vírgula_apenas_nas_colunas_específicas(dados):
    colunas_para_substituir = ['dias_aberta', 'meses_aberta', 'anos_aberta']

    # Função para substituir NaN por zero e o ponto por vírgula em colunas específicas
    def replace_nan_and_dot_to_comma_in_columns(dados, columns):
        for col in columns:
            if col in dados.columns:
                # Substituir NaN por zero
                dados[col] = dados[col].fillna(0)
                # Substituir o ponto por vírgula
                if pd.api.types.is_numeric_dtype(dados[col]):
                    dados[col] = dados[col].astype(str).str.replace('.', ',', regex=False)
        return dados

    # Aplicar a função ao DataFrame
    dados = replace_nan_and_dot_to_comma_in_columns(dados, colunas_para_substituir)
    return dados

def alterar_ponto_para_virgula_como_separador_de_casa_decimal_longitude_e_latitude(dados):
    dados['latitude'] = dados['latitude'].apply(lambda x: re.sub(r'\.', ',', str(x)))
    dados['longitude'] = dados['longitude'].apply(lambda x: re.sub(r'\.', ',', str(x)))
    return dados

def filtrar_as_linhas_de_data_de_abertura_de_empresa_a_partir_de_2021(dados):
    dados = dados[dados['data_abertura_empresa'].dt.year >= 2021]
    return dados

def usar_title_para_deixar_primeira_letra_como_maiuscula(dados):
    dados = dados.apply(lambda x: x.str.title() if x.dtype == "object" else x)
    return dados

def exportar_os_dados_agrupados_para_um_arquivo_CSV(dados):
    dados.to_csv(r'C:\Users\Ben-Hur\OneDrive\Desktop\Projeto Prefeitura\Arquivos Fontes\saida\EmpresasInativas.csv', index=False, sep=';',  encoding='utf-8')
    mensagem("Fim do programa. Até o próximo mês!!!")

def mensagem(mensagem):
    print(f'\n{mensagem}')


def main():
    dados = entrada_de_dados()
    dados = criar_coluna_nome_grupo_atividade_economica(dados)
    #dados = corrigir_nome_de_bairros(dados)
    dados = converter_as_colunas_de_data_para_o_tipo_datetime(dados)
    dados = calcular_tempo_que_a_empresa_ficou_aberta_em_dias_meses_e_anos(dados)
    dados = calcular_diferença_em_anos_e_meses(dados)
    dados = tranformar_valores_Nan_nas_latitude_e_longitude_em_0(dados)
    dados = alterar_o_nome_do_bairro(dados)
    dados = Substituir_ponto_decimal_por_vírgula_apenas_nas_colunas_específicas(dados)
    dados = alterar_ponto_para_virgula_como_separador_de_casa_decimal_longitude_e_latitude(dados)
    dados = filtrar_as_linhas_de_data_de_abertura_de_empresa_a_partir_de_2021(dados)
    dados = usar_title_para_deixar_primeira_letra_como_maiuscula(dados)
    exportar_os_dados_agrupados_para_um_arquivo_CSV(dados)
    

# Definição do programa principal será o main()
if __name__ == '__main__':
    main()
