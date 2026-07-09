import streamlit as st
import pandas as pd


from códigos.hd189733b import calcular_parametros as hd189733
from códigos.hatp32b import calcular_parametros as hatp32
from códigos.wasp107b import calcular_parametros as wasp107

# ======================================
# CONFIGURAÇÃO DA PÁGINA
# ======================================

st.set_page_config(
    page_title="Projeto Exoplanetas",
    page_icon="🌌",
    layout="wide"
)

st.title("🌌 Projeto Exoplanetas")
st.subheader("Cálculo de parâmetros físicos e orbitais de exoplanetas")
st.markdown("""""")
st.divider()


# ======================================
# ESCOLHA DO PLANETA
# ======================================

planeta = st.selectbox(
    "Escolha o exoplaneta",
    (
        "HD 189733 b",
        "HAT-P-32 b",
        "WASP-107 b"
    )
)

# ======================================
# CÁLCULOS
# ======================================

if planeta == "HD 189733 b":
    dados = hd189733()

elif planeta == "HAT-P-32 b":
    dados = hatp32()

elif planeta == "WASP-107 b":
    dados = wasp107()

# =====================================================
# RESULTADOS
# =====================================================

st.header("📊 Resultados")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Semieixo Maior",
        f"{dados['Semieixo (UA)']:.5f} UA"
    )

    st.metric(
        "Baricentro",
        f"{dados['Baricentro (km)']:.2f} km"
    )

    st.metric(
        "Densidade",
        f"{dados['Densidade (g/cm³)']:.3f} g/cm³"
    )

    st.metric(
        "Probabilidade de Trânsito",
        f"{dados['Probabilidade (%)']:.2f}%"
    )

    st.metric(
        "Tempo de Trânsito",
        f"{dados['Tempo (h)']:.2f} h"
    )

with col2:

    st.metric(
        "Luminosidade",
        f"{dados['Luminosidade (L☉)']:.3f} L☉"
    )

    st.metric(
        "Fluxo Estelar",
        f"{dados['Fluxo (W/m²)']:.2f} W/m²"
    )

    st.metric(
        "Grau de Insolação",
        f"{dados['Insolação']:.2f} S⊕"
    )

    st.metric(
        "Temperatura de Equilíbrio",
        f"{dados['Temperatura (K)']:.2f} K"
    )

    st.metric(
        "Zona Habitável",
        f"{dados['ZH interna']:.3f} – {dados['ZH externa']:.3f} UA"
    )

st.divider()

# =====================================================
# SITUAÇÃO DA ZONA HABITÁVEL
# =====================================================

if dados["Na zona habitável"]:
    st.success("✅ O planeta encontra-se na Zona Habitável.")
else:
    st.error("❌ O planeta encontra-se fora da Zona Habitável.")

# =====================================================
# TABELA
# =====================================================

st.header("📋 Resumo dos Resultados")

tabela = pd.DataFrame({

    "Parâmetro":[

        "Semieixo Maior (UA)",
        "Baricentro (km)",
        "Densidade (g/cm³)",
        "Probabilidade de Trânsito (%)",
        "Tempo de Trânsito (h)",
        "Luminosidade (L☉)",
        "Fluxo Estelar (W/m²)",
        "Grau de Insolação (S⊕)",
        "Temperatura de Equilíbrio (K)",
        "Zona Habitável Interna (UA)",
        "Zona Habitável Externa (UA)"

    ],

    "Valor":[

        round(dados["Semieixo (UA)"],5),

        round(dados["Baricentro (km)"],2),

        round(dados["Densidade (g/cm³)"],3),

        round(dados["Probabilidade (%)"],2),

        round(dados["Tempo (h)"],2),

        round(dados["Luminosidade (L☉)"],3),

        round(dados["Fluxo (W/m²)"],2),

        round(dados["Insolação"],2),

        round(dados["Temperatura (K)"],2),

        round(dados["ZH interna"],3),

        round(dados["ZH externa"],3)

    ]

})

st.dataframe(
    tabela,
    use_container_width=True,
    hide_index=True
)

# =====================================================
# DOWNLOAD
# =====================================================

st.download_button(

    label="📄 Baixar resultados (.csv)",

    data=tabela.to_csv(index=False),

    file_name=f"{planeta}.csv",

    mime="text/csv"

)

st.divider()

st.caption(
    "Projeto desenvolvido para a disciplina de Sistemas Planetários utilizando Python, SciPy, Pandas e Streamlit."
)