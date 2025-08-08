import pandas as pd
import streamlit as st
import plotly.express as px
import pycountry


def iso2_to_iso3(code):
    try:
        return pycountry.countries.get(alpha_2=code.upper()).alpha_3
    except:
        return 'UNK'


st.set_page_config(
    page_title='Dashboard de Salários na Área de Dados',
    page_icon=' 📊',
    layout='wide',
)

df = pd.read_csv("dados-imersao-final.csv")

df['residencia_iso3'] = df['residencia'].apply(iso2_to_iso3)

st.sidebar.header('🔎Filtros')

anos_disponiveis = sorted(df['ano'].unique())
anos_selecionados = st.sidebar.multiselect('Ano',
                                           anos_disponiveis,
                                           default=anos_disponiveis
                                           )

senioridades_disponiveis = sorted(df['senioridade'].unique())
senioridades_selecionadas = st.sidebar.multiselect('Senioridade',
                                                   senioridades_disponiveis,
                                                   default=senioridades_disponiveis
                                                   )

contratos_disponiveis = sorted(df['contrato'].unique())
contratos_selecionados = st.sidebar.multiselect('Contrato',
                                                contratos_disponiveis,
                                                default=contratos_disponiveis
                                                )

tipos_trabalhos_disponiveis = sorted(df['remoto'].unique())
tipos_trabalhos_selecionados = st.sidebar.multiselect('Tipo de Trabalho',
                                                      tipos_trabalhos_disponiveis,
                                                      default=tipos_trabalhos_disponiveis
                                                      )

tamanhos_empresas_disponiveis = sorted(df['tamanho_empresa'].unique())
tamanhos_empresas_selecionados = st.sidebar.multiselect('Tamanho da Empresa',
                                                        tamanhos_empresas_disponiveis,
                                                        default=tamanhos_empresas_disponiveis
                                                        )

pais_empresa_disponiveis = sorted(df['residencia_iso3'].unique())
pais_empresa_selecionados = st.sidebar.multiselect('País da Empresa',
                                                   pais_empresa_disponiveis,
                                                   default=pais_empresa_disponiveis
                                                   )

df_filtrado = df[
    (df['ano'].isin(anos_selecionados)) &
    (df['senioridade'].isin(senioridades_selecionadas)) &
    (df['contrato'].isin(contratos_selecionados)) &
    (df['remoto'].isin(tipos_trabalhos_selecionados)) &
    (df['tamanho_empresa'].isin(tamanhos_empresas_selecionados)) &
    (df['residencia_iso3'].isin(pais_empresa_selecionados))
]

st.title("🎲 Dashboard de Análise de Salários na Área de Dados")
st.markdown("Explore os dados salariais na área de dados nos últimos anos. Utilize os filtros à esquerda para refinar sua análise.")

st.subheader("Métricas gerais (Salário anual em USD)")

if not df_filtrado.empty:
    salario_medio = df_filtrado['usd'].mean()
    salario_mediano = df_filtrado['usd'].median()
    salario_maximo = df_filtrado['usd'].max()
    salario_minimo = df_filtrado['usd'].min()
    total_registros = df_filtrado.shape[0]
    cargo_mais_frequente = df_filtrado["cargo"].mode()[0]
else:
    salario_medio, salario_mediano, salario_maximo, salario_minimo, total_registros, cargo_mais_frequente = 0, 0, 0, 0, 0, ""

col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric("Salário médio", f"${salario_medio:,.0f}")
col2.metric("Mediana salários", f"${salario_mediano:,.0f}")
col3.metric("Salário máximo", f"${salario_maximo:,.0f}")
col4.metric("Salário mínimo", f"${salario_minimo:,.0f}")
col5.metric("Total de registros", f"{total_registros:,}")
col6.metric("Cargo mais frequente", cargo_mais_frequente)

st.markdown("---")

st.subheader("Gráficos")

col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    if not df_filtrado.empty:
        top_cargos = df_filtrado.groupby('cargo')['usd'].mean().nlargest(10).sort_values(ascending=True).reset_index()
        grafico_cargos = px.bar(
            top_cargos,
            x='usd',
            y='cargo',
            orientation='h',
            title="Top 10 cargos por salário médio",
            labels={'usd': 'Média salarial anual (USD)', 'cargo': ''}
        )
        grafico_cargos.update_layout(title_x=0.1, yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(grafico_cargos, use_container_width=True)
    else:
        st.warning("Nenhum dado para exibir no gráfico de cargos.")

with col_graf2:
    if not df_filtrado.empty:
        grafico_hist = px.histogram(
            df_filtrado,
            x='usd',
            nbins=30,
            title="Distribuição de salários anuais",
            labels={'usd': 'Faixa salarial (USD)', 'count': ''}
        )
        grafico_hist.update_layout(title_x=0.1)
        st.plotly_chart(grafico_hist, use_container_width=True)
    else:
        st.warning("Nenhum dado para exibir no gráfico de distribuição.")

col_graf3, col_graf4 = st.columns(2)

with col_graf3:
    if not df_filtrado.empty:
        remoto_contagem = df_filtrado['remoto'].value_counts().reset_index()
        remoto_contagem.columns = ['tipo_trabalho', 'quantidade']
        grafico_remoto = px.pie(
            remoto_contagem,
            names='tipo_trabalho',
            values='quantidade',
            title='Proporção dos tipos de trabalho',
            hole=0.5
        )
        grafico_remoto.update_traces(textinfo='percent+label')
        grafico_remoto.update_layout(title_x=0.1)
        st.plotly_chart(grafico_remoto, use_container_width=True)
    else:
        st.warning("Nenhum dado para exibir no gráfico dos tipos de trabalho.")

with col_graf4:
    if not df_filtrado.empty:
        df_ds = df_filtrado[df_filtrado['cargo'] == 'Data Scientist']
        media_ds_pais = df_ds.groupby('residencia_iso3')['usd'].mean().reset_index()
        grafico_paises = px.choropleth(media_ds_pais,
                                       locations='residencia_iso3',
                                       color='usd',
                                       color_continuous_scale='rdylgn',
                                       title='Salário médio de Cientista de Dados por país',
                                       labels={'usd': 'Salário médio (USD)', 'residencia_iso3': 'País'})
        grafico_paises.update_layout(title_x=0.1)
        st.plotly_chart(grafico_paises, use_container_width=True)
    else:
        st.warning("Nenhum dado para exibir no gráfico de países.")

st.subheader("Dados Detalhados")
st.dataframe(df_filtrado)
