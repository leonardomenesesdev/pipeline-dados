from processamento_dados import Dados

path_json = '/home/leo/Documentos/pipeline_dados/data_raw/dados_empresaA.json'
path_csv = '/home/leo/Documentos/pipeline_dados/data_raw/dados-empresaB.csv'


#Extract
print("DADOS EXTRAÍDOS")
dados_empresaA = Dados(path_json, 'json')
dados_empresaB = Dados(path_csv, 'csv')
print("EMPRESA A: ")
print(dados_empresaA.nome_colunas)
print("EMPRESA B: ")
print(dados_empresaB.nome_colunas)

#Transform
print("=================================================================")
print("DADOS TRANSFORMADOS")
print("NOVO NOME DAS COLUNAS")

key_mapping = {
    'Nome do Item':'Nome do Produto',
    'Classificação do Produto':'Categoria do Produto',
    'Valor em Reais (R$)':'Preço do Produto (R$)',
    'Quantidade em Estoque':'Quantidade em Estoque',
    'Nome da Loja':'Filial',
    'Data da Venda':'Data da Venda'
}
dados_empresaB.rename_columns(key_mapping)
print(dados_empresaB.get_columns(dados_empresaB.dados))
print(dados_empresaB.size_data())

print("DADOS FUSIONADOS")
dados_fusao = Dados.join(dados_empresaB, dados_empresaA)
print(dados_fusao.nome_colunas)
print(dados_fusao.qtd_linhas)


# LOAD
print("=================================================================")
print("DADOS PRONTOS PARA CARREGAMENTO")

dados_fusao.salvando_dados('/home/leo/Documentos/pipeline_dados/data_processed/dados_fusionados.csv')

print("DADOS CARREGADOS COM SUCESSO")