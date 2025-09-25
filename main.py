import pandas as pd
import plotly.express as px

# 1. Carregando os dados de PIB mundial
# Fonte dos dados: https://raw.githubusercontent.com/plotly/datasets/master/2014_world_gdp_with_codes.csv
url_dados = 'https://raw.githubusercontent.com/plotly/datasets/master/2014_world_gdp_with_codes.csv'
df = pd.read_csv(url_dados)
df.columns = ['PAÍS', 'PIB_BILHOES_USD', 'CÓDIGO'] # Renomeando colunas para clareza

# Convertendo PIB para valores numéricos (removendo possíveis caracteres não numéricos)
df['PIB_BILHOES_USD'] = pd.to_numeric(df['PIB_BILHOES_USD'], errors='coerce')

# Removendo linhas com valores nulos
df = df.dropna(subset=['PIB_BILHOES_USD'])

# Criando categorias de PIB para melhor visualização
df['CATEGORIA_PIB'] = pd.cut(df['PIB_BILHOES_USD'],
                            bins=[0, 10, 50, 200, 1000, float('inf')],
                            labels=['Muito Baixo (<10B)', 'Baixo (10-50B)', 'Médio (50-200B)',
                                   'Alto (200B-1T)', 'Muito Alto (>1T)'])

# Ordenando por PIB para melhor visualização
df = df.sort_values('PIB_BILHOES_USD', ascending=False)

# 2. Análise Descritiva dos Dados
analise_descritiva = df['PIB_BILHOES_USD'].describe().round(2)

# Criando estatísticas adicionais
total_pib_mundial = df['PIB_BILHOES_USD'].sum()
paises_por_categoria = df['CATEGORIA_PIB'].value_counts()

# 3. Criando Gráficos Interativos com Plotly

# Gráfico 1: Top 20 países por PIB
top_20 = df.head(20)
fig1 = px.bar(top_20,
              x="PIB_BILHOES_USD",
              y="PAÍS",
              orientation='h',
              title="Top 20 Países por PIB (Bilhões de USD)",
              labels={'PIB_BILHOES_USD': 'PIB (Bilhões de USD)', 'PAÍS': 'País'},
              color='PIB_BILHOES_USD',
              color_continuous_scale='viridis')

# Gráfico 2: Distribuição por categorias de PIB
fig2 = px.pie(values=paises_por_categoria.values,
              names=paises_por_categoria.index,
              title="Distribuição de Países por Categoria de PIB")

# 4. Gerando o Arquivo HTML

# Convertendo a análise descritiva para HTML
tabela_descritiva = pd.DataFrame(analise_descritiva).to_html(classes='table table-striped text-center', justify='center')

# Criando tabela com estatísticas gerais
stats_gerais = pd.DataFrame({
    'Estatística': ['Total de Países', 'PIB Mundial Total (Trilhões USD)', 'PIB Médio (Bilhões USD)', 'PIB Mediano (Bilhões USD)'],
    'Valor': [len(df), f'{total_pib_mundial/1000:.2f}', f'{df["PIB_BILHOES_USD"].mean():.2f}', f'{df["PIB_BILHOES_USD"].median():.2f}']
})
tabela_stats = stats_gerais.to_html(classes='table table-striped text-center', justify='center', index=False)

# Convertendo os gráficos do Plotly para HTML
grafico1_html = fig1.to_html(full_html=False, include_plotlyjs='cdn')
grafico2_html = fig2.to_html(full_html=False, include_plotlyjs='cdn')

# Combinando tudo em um único arquivo HTML
with open('analise_dados.html', 'w', encoding='utf-8') as f:
    f.write('<html>')
    f.write('<head>')
    f.write('<title>Análise do PIB Mundial 2014</title>')
    f.write('<link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">')
    f.write('</head>')
    f.write('<body class="container">')
    f.write('<h1 class="mt-4 text-center">Relatório de Análise do PIB Mundial 2014</h1>')
    f.write('<h2 class="mt-4">Estatísticas Gerais</h2>')
    f.write(tabela_stats)
    f.write('<h2 class="mt-4">Estatísticas Descritivas do PIB</h2>')
    f.write(tabela_descritiva)
    f.write('<h2 class="mt-4">Top 20 Países por PIB</h2>')
    f.write(grafico1_html)
    f.write('<h2 class="mt-4">Distribuição por Categorias de PIB</h2>')
    f.write(grafico2_html)
    f.write('</body>')
    f.write('</html>')

print("Arquivo 'analise_dados.html' gerado com sucesso!")
print("Abra este arquivo no seu navegador para visualizar a análise completa do PIB mundial.")
print(f"Total de países analisados: {len(df)}")
print(f"PIB mundial total: ${total_pib_mundial/1000:.2f} trilhões de USD")
