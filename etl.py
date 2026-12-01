import pandas as pd
import openpyxl

df = pd.read_csv('dashboard-fires-month-13-11-2026-10_34_27.csv')
nome_arquivo = 'quadro_queimadas2018-2026.xlsx'
df.to_excel(nome_arquivo, index=False)
print(f"Arquivo '{nome_arquivo}' criado com sucesso!")