from scipy.constants import G, pi, Stefan_Boltzmann
from math import asin, sqrt

# ==========================================================
# DADOS DA ESTRELA (HAT-P-32)
# ==========================================================

massa_estrela = 1.1 * 1.98847e30          # kg
raio_estrela = 1.4 * 6.957e8              # m
temperatura_estrela = 6001              # K

# ==========================================================
# DADOS DO PLANETA (HAT-P-32 b)
# ==========================================================

massa_planeta = 0.68 * 1.89813e27          # kg
raio_planeta = 1.98 * 7.1492e7             # m

periodo_dias = 2.21857567
periodo = periodo_dias * 24 * 3600         # segundos

albedo = 0.367

# ==========================================================
# CONSTANTES
# ==========================================================

UA = 1.495978707e11            # m
luminosidade_solar = 3.828e26  # W
constante_solar = 1361         # W/m²


# ==========================================================
# FUNÇÃO PRINCIPAL
# ==========================================================

def calcular_parametros():

    # ------------------------------
    # Semieixo maior
    # ------------------------------

    semieixo = (
        G * (massa_estrela + massa_planeta) * periodo**2
        / (4 * pi**2)
    ) ** (1 / 3)

    # ------------------------------
    # Baricentro
    # ------------------------------

    baricentro = (
        semieixo *
        massa_planeta /
        (massa_estrela + massa_planeta)
    )

    # ------------------------------
    # Densidade
    # ------------------------------

    densidade = (
        3 * massa_planeta
    ) / (
        4 * pi * raio_planeta**3
    )

    # ------------------------------
    # Probabilidade de trânsito
    # ------------------------------

    probabilidade = (
        raio_estrela + raio_planeta
    ) / semieixo

    # ------------------------------
    # Tempo de trânsito
    # ------------------------------

    tempo_transito = (
        periodo / pi
    ) * asin(
        (raio_estrela + raio_planeta) /
        semieixo
    )

    # ------------------------------
    # Luminosidade
    # ------------------------------

    luminosidade = (
        4
        * pi
        * raio_estrela**2
        * Stefan_Boltzmann
        * temperatura_estrela**4
    )

    # ------------------------------
    # Fluxo estelar
    # ------------------------------

    fluxo = luminosidade / (
        4 * pi * semieixo**2
    )

    # ------------------------------
    # Insolação
    # ------------------------------

    insolacao = fluxo / constante_solar

    # ------------------------------
    # Temperatura de equilíbrio
    # ------------------------------

    temperatura_equilibrio = (
        temperatura_estrela
        * sqrt(raio_estrela / (2 * semieixo))
        * ((1 - albedo) ** 0.25)
    )

    # ------------------------------
    # Zona habitável
    # ------------------------------

    luminosidade_relativa = ( luminosidade / luminosidade_solar)

    limite_interno = sqrt( luminosidade_relativa / 1.10 )

    limite_externo = sqrt( luminosidade_relativa / 0.53 )

    dentro_zona = (limite_interno <= semieixo / UA <= limite_externo)

    # ------------------------------
    # Resultados
    # ------------------------------

    resultados = {

        "Semieixo (m)": semieixo,
        "Semieixo (UA)": semieixo / UA,

        "Baricentro (m)": baricentro,
        "Baricentro (km)": baricentro / 1000,

        "Densidade (kg/m³)": densidade,
        "Densidade (g/cm³)": densidade / 1000,

        "Probabilidade": probabilidade,
        "Probabilidade (%)": probabilidade * 100,

        "Tempo (s)": tempo_transito,
        "Tempo (h)": tempo_transito / 3600,

        "Luminosidade (W)": luminosidade,
        "Luminosidade (L☉)": luminosidade / luminosidade_solar,

        "Fluxo (W/m²)": fluxo,
        "Insolação": insolacao,

        "Temperatura (K)": temperatura_equilibrio,
        "Temperatura (°C)": temperatura_equilibrio - 273.15,

        "ZH interna": limite_interno,
        "ZH externa": limite_externo,

        "Na zona habitável": dentro_zona

    }

    return resultados


# ==========================================================
# EXECUÇÃO
# ==========================================================

if __name__ == "__main__":

    resultados = calcular_parametros()

    print("\n")
    print("=" * 55)
    print("HAT-P-32 b")
    print("=" * 55)

    print(f"\nSemieixo maior:")
    print(f"{resultados['Semieixo (m)']:.3e} m")
    print(f"{resultados['Semieixo (UA)']:.5f} UA")

    print(f"\nBaricentro:")
    print(f"{resultados['Baricentro (m)']:.3e} m")
    print(f"{resultados['Baricentro (km)']:.2f} km")

    print(f"\nDensidade:")
    print(f"{resultados['Densidade (kg/m³)']:.2f} kg/m³")
    print(f"{resultados['Densidade (g/cm³)']:.3f} g/cm³")

    print(f"\nProbabilidade de trânsito:")
    print(f"{resultados['Probabilidade']:.4f}")
    print(f"{resultados['Probabilidade (%)']:.2f} %")

    print(f"\nTempo de trânsito:")
    print(f"{resultados['Tempo (s)']:.2f} s")
    print(f"{resultados['Tempo (h)']:.2f} horas")

    print(f"\nLuminosidade:")
    print(f"{resultados['Luminosidade (W)']:.3e} W")
    print(f"{resultados['Luminosidade (L☉)']:.3f} L☉")

    print(f"\nFluxo estelar:")
    print(f"{resultados['Fluxo (W/m²)']:.2f} W/m²")

    print(f"\nGrau de insolação:")
    print(f"{resultados['Insolação']:.2f} S⊕")

    print(f"\nTemperatura de equilíbrio:")
    print(f"{resultados['Temperatura (K)']:.2f} K")
    print(f"{resultados['Temperatura (°C)']:.2f} °C")

    print(f"\nZona de habitabilidade:")
    print(f"Limite interno: {resultados['ZH interna']:.3f} UA")
    print(f"Limite externo: {resultados['ZH externa']:.3f} UA")

    if resultados["Na zona habitável"]:
        print("O planeta encontra-se na zona habitável.")
    else:
        print("O planeta encontra-se fora da zona habitável.")       

