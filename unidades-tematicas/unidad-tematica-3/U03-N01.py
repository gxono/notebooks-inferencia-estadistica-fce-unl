# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo>=0.20",
#     "numpy",
#     "scipy",
#     "pandas",
#     "plotly",
# ]
# ///

import marimo

__generated_with = "0.20.4"
app = marimo.App(width="medium", app_title="U03-N01 · Diferencia de medias")


# ─────────────────────────────────────────────────────────────────────────────
# Dependencias
# ─────────────────────────────────────────────────────────────────────────────
@app.cell(hide_code=True)
def _():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
    from scipy import stats

    AZUL, ROJO, VERDE, GRIS = "#1f6fd1", "#d1342f", "#2a9d4b", "#444444"

    def layout_base(fig, height=300, **kw):
        """Estilo común: sin zoom accidental, márgenes ajustados."""
        base = dict(
            height=height,
            margin=dict(l=60, r=30, t=50, b=50),
            template="plotly_white",
            dragmode=False,
            hovermode="closest",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
        )
        fig.update_layout(**base)
        fig.update_layout(**kw)
        fig.update_xaxes(fixedrange=True)
        fig.update_yaxes(fixedrange=True)
        return fig

    return AZUL, GRIS, ROJO, VERDE, go, layout_base, make_subplots, mo, np, pd, stats


@app.cell(hide_code=True)
def _():
    # Datos del enunciado
    x_bar, y_bar = 1245, 1087  # medias relevadas (miles de USD)
    sigma = 10  # desvío poblacional supuesto
    n_x, n_y = 38, 41  # tamaños de muestra
    d_obs = x_bar - y_bar  # 158
    return d_obs, n_x, n_y, sigma, x_bar, y_bar


@app.cell(hide_code=True)
def _(mo):
    reiniciar = mo.ui.button(
        value=0,
        on_click=lambda v: v + 1,
        label="🔄 Nueva simulación",
        kind="neutral",
        tooltip="Vuelve a sortear todas las muestras del cuaderno",
    )
    return (reiniciar,)


@app.cell(hide_code=True)
def _(mo, reiniciar):
    mo.hstack(
        [
            mo.md("# U03-N01 · Diferencia de medias e intervalos de confianza"),
            reiniciar,
        ],
        justify="space-between",
        align="center",
    )
    return


# ─────────────────────────────────────────────────────────────────────────────
# Situación 1
# ─────────────────────────────────────────────────────────────────────────────
@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Situación 1

    En 2019, el gobierno de una provincia habilitó una zona franca industrial, con el objetivo declarado de aumentar las exportaciones de las empresas radicadas en esa área. Para evaluar su impacto, un equipo de economistas relevó el valor promedio exportado anual (en miles de USD) de una muestra de empresas manufactureras de la zona franca y de otra muestra de empresas similares ubicadas fuera de ella, todas con perfil exportador previo comparable. La variabilidad poblacional en ambos casos se supone que es de 10 miles de dólares.

    Los datos relevados correspondientes al año 2023 fueron

    |             Grupo             |  $n$ | Media (miles de USD) |
    |:-----------------------------:|:----:|:--------------------:|
    |    Empresas en zona franca    |  38  |         1245         |
    | Empresas fuera de zona franca |  41  |         1087         |

    ### Variables

    - $X$: Valor promedio exportado anual (en miles de USD) de empresas manufactureras de la zona franca.
    - $Y$: Valor promedio exportado anual (en miles de USD) de empresas manufactureras, con similares características a las radicadas en la zona franca pero que no se encuentran en dicha zona.

    ### Conclusión

    Dado que

    $$\bar{x} - \bar{y} = 158$$

    en promedio, las empresas manufactureras radicadas en la zona franca exportaron USD 158 000 anuales más que empresas manufactureras comparables ubicadas fuera de ella, durante el año 2023.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(
        mo.md(
            "**Una consultora privada realizó el relevamiento de igual forma pero dice que llegó a otra conclusión, ¿es esto posible?**"
        ),
        kind="warn",
    )
    return


# ─────────────────────────────────────────────────────────────────────────────
# DL01
# ─────────────────────────────────────────────────────────────────────────────
@app.cell(hide_code=True)
def _(mo):
    n_muestras = mo.ui.slider(
        1, 200, value=20, step=1, show_value=True, label="Cantidad de muestras"
    )
    return (n_muestras,)


@app.cell(hide_code=True)
def _(mo, n_muestras):
    mo.md(rf"""
    ## U03-N01:DL01

    Para responder esta pregunta, simulemos qué pasaría si se repitiera el relevamiento con nuevas muestras aleatorias de las mismas poblaciones. Tomemos muchas muestras distintas de 38 y 41 elementos para las empresas en zona franca y las empresas fuera de la zona franca respectivamente, asumiendo que las medias poblacionales son efectivamente 1245 y 1087 (los valores relevados) y que el desvío poblacional en ambos casos es de 10, tal como se supuso en el enunciado.

    {n_muestras}

    Los resultados se pueden ver en la siguiente tabla, donde $\bar{{x}}$ es la media para las empresas en zona franca, $\bar{{y}}$ la media para las empresas fuera de zona franca y $\bar{{x}} - \bar{{y}}$ su diferencia. **Seleccioná filas** de la tabla para resaltar esas muestras en los gráficos de abajo.
    """)
    return


@app.cell(hide_code=True)
def _(n_muestras, n_x, n_y, np, pd, reiniciar, sigma, x_bar, y_bar):
    _rng = np.random.default_rng(1000 + reiniciar.value)
    _k = n_muestras.value
    medias_x = _rng.normal(x_bar, sigma, size=(_k, n_x)).mean(axis=1)
    medias_y = _rng.normal(y_bar, sigma, size=(_k, n_y)).mean(axis=1)
    diferencias = medias_x - medias_y

    df_medias = pd.DataFrame(
        {
            "Muestra": np.arange(1, _k + 1),
            "x̄ (zona franca)": medias_x.round(2),
            "ȳ (fuera de zona)": medias_y.round(2),
            "x̄ − ȳ": diferencias.round(2),
        }
    )
    return df_medias, diferencias, medias_x, medias_y


@app.cell(hide_code=True)
def _(df_medias, mo):
    tabla_medias = mo.ui.table(
        df_medias,
        selection="multi",
        page_size=10,
        show_column_summaries=True,
        label="Medias simuladas",
    )
    return (tabla_medias,)


@app.cell(hide_code=True)
def _(diferencias, mo, tabla_medias):
    mo.hstack(
        [
            tabla_medias,
            mo.vstack(
                [
                    mo.stat(
                        f"{diferencias.mean():.2f}",
                        label="Media de las diferencias",
                        caption="miles de USD",
                    ),
                    mo.stat(
                        f"{diferencias.min():.2f}",
                        label="Diferencia mínima",
                        caption="miles de USD",
                    ),
                    mo.stat(
                        f"{diferencias.max():.2f}",
                        label="Diferencia máxima",
                        caption="miles de USD",
                    ),
                ]
            ),
        ],
        widths=[3, 1],
        align="start",
    )
    return


@app.cell(hide_code=True)
def _(tabla_medias):
    # Índices (base 0) de las muestras seleccionadas en la tabla
    seleccion = (
        [int(m) - 1 for m in tabla_medias.value["Muestra"]]
        if len(tabla_medias.value) > 0
        else []
    )
    return (seleccion,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Veamos un gráfico para representar los valores de las medias de cada muestra.
    """)
    return


@app.cell(hide_code=True)
def _(AZUL, GRIS, ROJO, go, layout_base, medias_x, medias_y, np, seleccion, x_bar, y_bar):
    def _():
        k = len(medias_x)
        idx = np.arange(1, k + 1)
        tam = max(4, -0.03 * k + 10.88)

        # Segmentos verticales entre ȳ y x̄ de cada muestra
        seg_x = np.repeat(idx, 3).astype(float)
        seg_y = np.column_stack([medias_y, medias_x, np.full(k, np.nan)]).ravel()
        seg_x[2::3] = np.nan

        fig = go.Figure()
        fig.add_trace(
            go.Scatter(x=seg_x, y=seg_y, mode="lines", line=dict(color=GRIS, width=1),
                       hoverinfo="skip", showlegend=False)
        )
        fig.add_trace(
            go.Scatter(x=idx, y=medias_x, mode="markers", name="x̄ (zona franca)",
                       marker=dict(color=AZUL, size=tam),
                       hovertemplate="Muestra %{x}<br>x̄ = %{y:.2f}<extra></extra>")
        )
        fig.add_trace(
            go.Scatter(x=idx, y=medias_y, mode="markers", name="ȳ (fuera de zona)",
                       marker=dict(color=ROJO, size=tam),
                       hovertemplate="Muestra %{x}<br>ȳ = %{y:.2f}<extra></extra>")
        )
        if seleccion:
            s = np.array(seleccion)
            fig.add_trace(
                go.Scatter(x=np.r_[s, s] + 1, y=np.r_[medias_x[s], medias_y[s]],
                           mode="markers", name="Seleccionadas",
                           marker=dict(size=tam + 8, color="rgba(0,0,0,0)",
                                       line=dict(color="orange", width=3)),
                           hoverinfo="skip")
            )
        fig.add_hline(y=x_bar, line=dict(color=AZUL, dash="dash"),
                      annotation_text=f"x̄ = {x_bar}", annotation_position="right",
                      annotation_font=dict(color=AZUL))
        fig.add_hline(y=y_bar, line=dict(color=ROJO, dash="dash"),
                      annotation_text=f"ȳ = {y_bar}", annotation_position="right",
                      annotation_font=dict(color=ROJO))
        layout_base(fig, height=330, xaxis_title="Número de muestra",
                    yaxis_title="Media muestral", margin=dict(r=90))
        return fig

    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Si graficamos estas diferencias por separado, para notar mejor sus amplitudes, tenemos la siguiente imagen, en donde $d$ es la diferencia de medias que obtuvo el gobierno de la provincia.
    """)
    return


@app.cell(hide_code=True)
def _(GRIS, VERDE, d_obs, diferencias, go, layout_base, np, seleccion):
    def _():
        k = len(diferencias)
        idx = np.arange(1, k + 1)
        colores = [("orange" if i in seleccion else GRIS) for i in range(k)]
        fig = go.Figure(
            go.Bar(x=idx, y=diferencias, marker_color=colores,
                   width=0.25 if k > 1 else 0.1,
                   hovertemplate="Muestra %{x}<br>x̄ − ȳ = %{y:.2f}<extra></extra>",
                   showlegend=False)
        )
        fig.add_hline(y=d_obs, line=dict(color=VERDE, width=2),
                      annotation_text=f"d = {d_obs}", annotation_position="right",
                      annotation_font=dict(color=VERDE))
        layout_base(fig, height=300, xaxis_title="Número de muestra",
                    yaxis_title="Diferencia de medias", margin=dict(r=90))
        return fig

    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Como podemos ver, hay variabilidad en las posibles diferencias de medias, aunque acotada: en todas las muestras simuladas la diferencia sigue siendo positiva y de una magnitud similar. Esto sugiere que, si los supuestos del enunciado son correctos, es poco probable que la sola variabilidad muestral explique una conclusión opuesta por parte de la consultora privada, más bien habría que pensar en otras causas, como diferencias en la metodología del relevamiento, el período considerado, o el hecho de que esto es un estudio observacional (las empresas no fueron asignadas al azar a la zona franca) y no un experimento controlado.
    """)
    return


# ─────────────────────────────────────────────────────────────────────────────
# DL02
# ─────────────────────────────────────────────────────────────────────────────
@app.cell(hide_code=True)
def _(mo):
    dist_pob = mo.ui.dropdown(
        options=["Uniforme", "Exponencial (asimétrica)", "Normal"],
        value="Uniforme",
        label="Distribución poblacional",
    )
    n_muestras_u = mo.ui.slider(
        100, 2000, value=500, step=100, show_value=True, label="Cantidad de muestras"
    )
    tam_x = mo.ui.slider(2, 100, value=38, show_value=True, label="Tamaño de muestra en zona franca ($n_X$)")
    tam_y = mo.ui.slider(2, 100, value=41, show_value=True, label="Tamaño de muestra fuera de zona ($n_Y$)")
    return dist_pob, n_muestras_u, tam_x, tam_y


@app.cell(hide_code=True)
def _(dist_pob, mo, n_muestras_u, tam_x, tam_y):
    mo.vstack(
        [
            mo.md("""
    ## U03-N01:DL02

    Para ver que no es necesario que las distribuciones sean normales, supongamos que el valor exportado sigue una distribución **uniforme** con medias de 1245 (zona franca) y 1087 (fuera de zona franca) y con una desviación estándar de 10 en ambos casos. Tomemos muchas muestras distintas de 38 y 41 elementos para las empresas en zona franca y las empresas fuera de la zona franca respectivamente.
    """),
            mo.callout(
                mo.vstack(
                    [
                        mo.hstack([dist_pob, n_muestras_u], justify="start", gap=2),
                        mo.hstack([tam_x, tam_y], justify="start", gap=2),
                        mo.md(
                            "*Probá también con una población asimétrica (exponencial) y con tamaños de muestra chicos: ¿qué pasa con la forma de la distribución de las medias?*"
                        ),
                    ]
                ),
                kind="info",
            ),
        ]
    )
    return


@app.cell(hide_code=True)
def _(dist_pob, np):
    def muestrear(rng, mu, s, size):
        """Muestras de una población con media mu y desvío s."""
        tipo = dist_pob.value
        if tipo == "Uniforme":
            a = s * np.sqrt(3)
            return rng.uniform(mu - a, mu + a, size=size)
        if tipo.startswith("Exponencial"):
            # Exponencial desplazada: media mu, desvío s
            return mu - s + rng.exponential(s, size=size)
        return rng.normal(mu, s, size=size)

    return (muestrear,)


@app.cell(hide_code=True)
def _(muestrear, n_muestras_u, np, reiniciar, sigma, tam_x, tam_y, x_bar, y_bar):
    _rng = np.random.default_rng(2000 + reiniciar.value)
    nx_u, ny_u = tam_x.value, tam_y.value
    medias_xu = muestrear(_rng, x_bar, sigma, (n_muestras_u.value, nx_u)).mean(axis=1)
    medias_yu = muestrear(_rng, y_bar, sigma, (n_muestras_u.value, ny_u)).mean(axis=1)
    diferencias_u = medias_xu - medias_yu
    una_x = muestrear(_rng, x_bar, sigma, nx_u)
    una_y = muestrear(_rng, y_bar, sigma, ny_u)
    return diferencias_u, medias_xu, medias_yu, nx_u, ny_u, una_x, una_y


@app.cell(hide_code=True)
def _(AZUL, ROJO, dist_pob, go, layout_base, make_subplots, nx_u, ny_u, una_x, una_y):
    def _():
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=(f"Una muestra para zona franca (n = {nx_u})",
                            f"Una muestra para zona no franca (n = {ny_u})"),
        )
        fig.add_trace(go.Histogram(x=una_x, marker_color=AZUL, opacity=0.8, nbinsx=12,
                                   showlegend=False), 1, 1)
        fig.add_trace(go.Histogram(x=una_y, marker_color=ROJO, opacity=0.8, nbinsx=12,
                                   showlegend=False), 1, 2)
        layout_base(fig, height=280, bargap=0.05,
                    title=dict(text=f"Población: {dist_pob.value}", x=0.5, y=0.99, font=dict(size=13)))
        fig.update_layout(margin=dict(t=70))
        return fig

    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    A continuación, veamos la distribución de medias de estas muestras.
    """)
    return


@app.cell(hide_code=True)
def _(AZUL, ROJO, go, layout_base, make_subplots, medias_xu, medias_yu, x_bar, y_bar):
    def _():
        fig = make_subplots(rows=1, cols=2, subplot_titles=(
            "Dist. de medias para zona franca", "Dist. de medias para zona no franca"))
        fig.add_trace(go.Histogram(x=medias_xu, marker_color=AZUL, opacity=0.8,
                                   showlegend=False), 1, 1)
        fig.add_trace(go.Histogram(x=medias_yu, marker_color=ROJO, opacity=0.8,
                                   showlegend=False), 1, 2)
        fig.add_vline(x=x_bar, line_color="black", row=1, col=1,
                      annotation_text=f"x̄ = {x_bar}")
        fig.add_vline(x=y_bar, line_color="black", row=1, col=2,
                      annotation_text=f"ȳ = {y_bar}")
        fig.update_xaxes(title_text="Media de las muestras")
        fig.update_yaxes(title_text="Frecuencia", row=1, col=1)
        layout_base(fig, height=300, bargap=0.05)
        return fig

    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Si estandarizamos las variables $\bar{X}$ e $\bar{Y}$ según

    $$Z_X = \frac{\bar{X} - \mu_X}{\sigma_X / \sqrt{n_X}} \quad\text{y}\quad Z_Y = \frac{\bar{Y} - \mu_Y}{\sigma_Y / \sqrt{n_Y}}$$

    tenemos las siguientes gráficas.
    """)
    return


@app.cell(hide_code=True)
def _(np, stats):
    xs_norm = np.linspace(-4, 4, 200)
    pdf_norm = stats.norm.pdf(xs_norm)
    return pdf_norm, xs_norm


@app.cell(hide_code=True)
def _(AZUL, ROJO, go, layout_base, make_subplots, medias_xu, medias_yu, np, nx_u, ny_u, pdf_norm, sigma, x_bar, xs_norm, y_bar):
    def _():
        z1 = (medias_xu - x_bar) / (sigma / np.sqrt(nx_u))
        z2 = (medias_yu - y_bar) / (sigma / np.sqrt(ny_u))
        fig = make_subplots(rows=1, cols=2, subplot_titles=(
            "Dist. de medias estandarizadas · zona franca",
            "Dist. de medias estandarizadas · zona no franca"))
        for col, z, c in ((1, z1, AZUL), (2, z2, ROJO)):
            fig.add_trace(go.Histogram(x=z, histnorm="probability density", marker_color=c,
                                       opacity=0.75, showlegend=False), 1, col)
            fig.add_trace(go.Scatter(x=xs_norm, y=pdf_norm, mode="lines", name="N(0, 1)",
                                     line=dict(color="black", width=2), showlegend=(col == 1)),
                          1, col)
        fig.update_xaxes(range=[-4, 4])
        layout_base(fig, height=300, bargap=0.05)
        fig.update_layout(margin=dict(t=80))
        return fig

    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Podemos ver que si el tamaño de cada muestra (38 y 41, no la cantidad de muestras simuladas) es lo suficientemente grande, las distribuciones de medias tienden a una distribución acampanada: esto es el **Teorema Central del Límite** en acción.

    Nuevamente, calculemos la diferencia de medias. Dado que la diferencia de medias es una combinación lineal de las medias, es de esperar que su distribución también sea acampanada.
    """)
    return


@app.cell(hide_code=True)
def _(GRIS, d_obs, diferencias_u, go, layout_base, make_subplots, np, nx_u, ny_u, pdf_norm, sigma, xs_norm):
    def _():
        se = np.sqrt(sigma**2 / nx_u + sigma**2 / ny_u)
        bins = 1 + int(np.floor(np.log2(len(diferencias_u))))  # regla de Sturges
        z = (diferencias_u - d_obs) / se

        fig = make_subplots(rows=1, cols=2, subplot_titles=(
            "Distribución sin estandarizar (frecuencias)",
            "Distribución estandarizada (densidad)"))
        fig.add_trace(go.Histogram(x=diferencias_u, nbinsx=bins, marker_color=GRIS,
                                   opacity=0.8, showlegend=False), 1, 1)
        fig.add_vline(x=d_obs, line_color="black", row=1, col=1,
                      annotation_text=f"d = {d_obs}")
        fig.add_trace(go.Histogram(x=z, nbinsx=bins, histnorm="probability density",
                                   marker_color=GRIS, opacity=0.8, showlegend=False), 1, 2)
        fig.add_trace(go.Scatter(x=xs_norm, y=pdf_norm, mode="lines", name="N(0, 1)",
                                 line=dict(color="black", width=2)), 1, 2)
        fig.update_xaxes(title_text="Diferencia de medias", row=1, col=1)
        fig.update_xaxes(range=[-4, 4], row=1, col=2)
        fig.update_yaxes(title_text="Frecuencia", row=1, col=1)
        layout_base(fig, height=300, bargap=0.05)
        fig.update_layout(margin=dict(t=80))
        return fig

    _()
    return


# ─────────────────────────────────────────────────────────────────────────────
# Intervalos de confianza
# ─────────────────────────────────────────────────────────────────────────────
@app.cell(hide_code=True)
def _(mo):
    n_muestras_ic = mo.ui.slider(
        10, 200, value=30, step=1, show_value=True, label="Cantidad de muestras"
    )
    nivel_confianza = mo.ui.slider(
        0, 99.9, value=95, step=0.1, show_value=True, label="Nivel de confianza (%)"
    )
    return n_muestras_ic, nivel_confianza


@app.cell(hide_code=True)
def _(mo, n_muestras_ic, nivel_confianza):
    mo.vstack(
        [
            mo.md("""
    ## Intervalos de confianza

    Retomemos la pregunta de la consultora privada, pero pensándola en términos de intervalos de confianza. Simulemos varias diferencias de medias, y para cada una construyamos un intervalo de confianza. Si el método es correcto, esperamos que ese intervalo contenga la verdadera diferencia (158) en aproximadamente ese porcentaje de las veces, ni más, ni menos.
    """),
            mo.hstack([n_muestras_ic, nivel_confianza], justify="start", gap=2),
        ]
    )
    return


@app.cell(hide_code=True)
def _(n_x, n_y, np, reiniciar, sigma, x_bar, y_bar):
    # 200 diferencias fijas: al mover el deslizador se "revelan" más muestras
    _rng = np.random.default_rng(4 + reiniciar.value)
    dif_ic_max = (
        _rng.normal(x_bar, sigma, size=(200, n_x)).mean(axis=1)
        - _rng.normal(y_bar, sigma, size=(200, n_y)).mean(axis=1)
    )
    return (dif_ic_max,)


@app.cell(hide_code=True)
def _(d_obs, dif_ic_max, n_muestras_ic, n_x, n_y, nivel_confianza, np, sigma, stats):
    se_ic = np.sqrt(sigma**2 / n_x + sigma**2 / n_y)
    z_ic = stats.norm.isf((1 - nivel_confianza.value / 100) / 2)
    err_ic = z_ic * se_ic
    vals_ic = dif_ic_max[: n_muestras_ic.value]
    contiene = np.abs(vals_ic - d_obs) <= err_ic
    cobertura = 100 * contiene.mean()
    return cobertura, contiene, err_ic, se_ic, vals_ic, z_ic


@app.cell(hide_code=True)
def _(cobertura, contiene, err_ic, mo, nivel_confianza, z_ic):
    mo.hstack(
        [
            mo.stat(f"{nivel_confianza.value:.1f} %", label="Nivel de confianza elegido"),
            mo.stat(
                f"{cobertura:.0f} %",
                label="Cobertura observada",
                caption=f"{contiene.sum()} de {len(contiene)} intervalos contienen 158",
                direction="increase" if cobertura >= nivel_confianza.value else "decrease",
            ),
            mo.stat(f"{z_ic:.3f}", label="Valor crítico z"),
            mo.stat(f"± {err_ic:.2f}", label="Margen de error", caption="miles de USD"),
        ],
        justify="space-around",
    )
    return


@app.cell(hide_code=True)
def _(ROJO, VERDE, contiene, d_obs, err_ic, go, layout_base, n_muestras_ic, nivel_confianza, np, vals_ic):
    def _():
        idx = np.arange(1, len(vals_ic) + 1)
        tam = max(4, -0.03 * n_muestras_ic.value + 10.88)
        fig = go.Figure()
        for mask, color, nombre, simbolo in (
            (contiene, VERDE, "IC contiene la diferencia verdadera", "circle"),
            (~contiene, ROJO, "IC no contiene la diferencia verdadera", "x"),
        ):
            fig.add_trace(go.Scatter(
                x=idx[mask], y=vals_ic[mask], mode="markers", name=nombre,
                marker=dict(color=color, size=tam, symbol=simbolo),
                error_y=dict(type="constant", value=err_ic, color=color, thickness=1.5, width=3),
                customdata=np.column_stack([vals_ic[mask] - err_ic, vals_ic[mask] + err_ic]),
                hovertemplate="Muestra %{x}<br>x̄ − ȳ = %{y:.2f}<br>"
                              "IC = [%{customdata[0]:.2f}, %{customdata[1]:.2f}]<extra></extra>",
            ))
        fig.add_hline(y=d_obs, line=dict(color="black", dash="dash"),
                      annotation_text="Diferencia verdadera = 158",
                      annotation_position="bottom right")
        layout_base(
            fig, height=440,
            title=dict(text=f"Intervalos de confianza del {nivel_confianza.value:.1f}% "
                            f"para la diferencia de medias", x=0.5),
            xaxis_title="Número de muestra",
            yaxis_title="Diferencia de medias (miles de USD)",
            legend=dict(orientation="h", yanchor="top", y=-0.15, x=0),
        )
        fig.update_yaxes(range=[d_obs - 17, d_obs + 17])
        fig.update_layout(margin=dict(t=60, b=110))
        return fig

    _()
    return


@app.cell(hide_code=True)
def _(mo, se_ic):
    mo.md(rf"""
    El % de intervalos que efectivamente contienen a la diferencia verdadera (158) debería acercarse al nivel de confianza elegido: eso es lo que significa "nivel de confianza". No que este intervalo en particular sea correcto, sino que el *método* acierta esa proporción de las veces si repetimos el estudio muchas veces.

    Cada intervalo se construye como

    $$(\bar{{x}} - \bar{{y}}) \pm z_{{\alpha/2}} \sqrt{{\frac{{\sigma_X^2}}{{n_X}} + \frac{{\sigma_Y^2}}{{n_Y}}}}, \qquad \sqrt{{\frac{{10^2}}{{38}} + \frac{{10^2}}{{41}}}} \approx {se_ic:.3f}$$

    Experimentá moviendo los deslizadores de arriba: probá con pocas muestras y muchas, con niveles de confianza altos (99%) y más bajos (80%), y observá cómo cambian tanto el ancho de los intervalos como el % de cobertura obtenido. Con el botón **🔄 Nueva simulación** del inicio podés sortear un conjunto nuevo de muestras.
    """)
    return


if __name__ == "__main__":
    app.run()
