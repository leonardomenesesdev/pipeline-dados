import json
import csv
from xxlimited import new
class Dados:
    def __init__(self, path, tipo_dados):
        self.path = path
        self.tipo_dados = tipo_dados
        self.dados = None
        self.dados = self.leitura_dados()
        self.nome_colunas = self.get_columns(self.dados)
        self.qtd_linhas = self.size_data()

    def leitura_json(self):
        dados_json = []
        with open(self.path, 'r') as file:
            dados_json = json.load(file)
        return dados_json
        
    def leitura_csv(self):
        dados_csv = []
        with open(self.path, 'r') as file:
            spamreader = csv.DictReader(file)
            for row in spamreader:
                dados_csv.append(row)
        return dados_csv

    def leitura_dados(self):
        if self.tipo_dados == 'json':
            return self.leitura_json()
        elif self.tipo_dados == 'csv':
            return self.leitura_csv()
        elif self.tipo_dados == 'list':
            dados = self.path
            self.path = 'lista em memória'
            return dados
        else:
            raise ValueError("Tipo de arquivo não suportado. Use 'json' ou 'csv'.")
    
    def get_columns(self, dados):
        return list(dados[0].keys())

    def rename_columns(self, key_mapping):
        new_dados_csv = []
        for old_dict in self.dados:
            dict_tempo = {}
            for old_key, new_key in key_mapping.items():
                dict_tempo[new_key] = old_dict[old_key]
            new_dados_csv.append(dict_tempo)
        self.dados = new_dados_csv
        self.nome_colunas = self.get_columns(self.dados)

    def size_data(self):
        return len(self.dados)
    
    def join(dadosA, dadosB):
        combined_list = []
        combined_list.extend(dadosA.dados)
        combined_list.extend(dadosB.dados)
        return Dados(combined_list, 'list')
    

    def transformando_dados_tabela(self):
        dados_combinados_tabela = [self.nome_colunas]
        for row in self.dados:
            linha = []
            for col in self.nome_colunas:
                linha.append(row.get(col, 'Indisponível'))
            dados_combinados_tabela.append(linha)
        return dados_combinados_tabela

    def salvando_dados(self, path):
        dados_combinados_tabela = self.transformando_dados_tabela()
        with open(path, 'w') as file:
            writer = csv.writer(file)
            writer.writerows(dados_combinados_tabela)