
import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Frota de Veículos - MG",
    page_icon="🚗",
    layout="wide"
)


st.title("Frota de Veículos de Minas Gerais")
st.header("Análise da frota - Dezembro de 2025")


df = pd.read_csv("numero_veiculos.csv")


df = df[
    (df["ano"] == 2025) &
    (df["mes"] == 12) &
    (df["id_municipio_nome"].isin([
        "Belo Horizonte",
        "Betim",
        "Contagem"
    ]))
]


df = df[
    ["id_municipio_nome", "tipo_veiculo", "quantidade"]
]


df = df[df["quantidade"] > 0]

st.sidebar.title("Menu")
opcao = st.sidebar.radio(
    "Escolha a visualização:",
    ["Tabela", "Gráficos"]
)


if opcao == "Tabela":

    st.header("Tabela de veículos")

    st.dataframe(
        df,
        use_container_width=True
    )


elif opcao == "Gráficos":

    st.header("Distribuição da frota por cidade")

    
    df_bh = df[
        df["id_municipio_nome"] == "Belo Horizonte"
    ]

    fig_bh = px.pie(
        df_bh,
        names="tipo_veiculo",
        values="quantidade",
        title="Frota de Belo Horizonte"
    )

    st.plotly_chart(
        fig_bh,
        use_container_width=True
    )

    
    df_betim = df[
        df["id_municipio_nome"] == "Betim"
    ]

    fig_betim = px.pie(
        df_betim,
        names="tipo_veiculo",
        values="quantidade",
        title="Frota de Betim"
    )

    st.plotly_chart(
        fig_betim,
        use_container_width=True
    )

    
    df_contagem = df[
        df["id_municipio_nome"] == "Contagem"
    ]

    fig_contagem = px.pie(
        df_contagem,
        names="tipo_veiculo",
        values="quantidade",
        title="Frota de Contagem"
    )

    st.plotly_chart(
        fig_contagem,
        use_container_width=True
    )



