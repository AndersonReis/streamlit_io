import streamlit as st
import pandas as pd

# --- titulo da Pagina --- #

st.title("Pagina Retorno dos Investimentos")

# --- Camp para enviar o arquivo --- #

upload = st.file_uploader(

    label='Envie o arquivo CSV',
    type='csv'
)

# --- Verificar se o File foi enviado --- #

if upload is not None:

    try:
        # --- Mostrar um pedaço do arquivo --- #
        df = pd.read_csv(upload)
        st.success('Arquivo carregado com sucesso !')
        st.write('As 5 primeiras entradas do arquivo.')
        st.dataframe(df.head())

        # ---  plotar graficos de linha dos Investimentos --- #
        st.subheader('Invertimento por meio de comunicação')
        df_invertimetos = df[['TV', 'Radio', 'Newspaper']]
        st.line_chart(df_invertimetos)

        # --- plotar Grafico de barras do retorno --- #
        st.subheader('Retorno')
        df_retorno = df['Sales']
        st.bar_chart(df_retorno) 

    except Exception as e:
        st.error(f"Erro ao carregar o arquivo: {e}. Certique-se de que é um arquivo CSV válido!")

