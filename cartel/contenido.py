"""Contenido del cartel. Todo el texto vive aquí para editarlo sin tocar el diseño.

Reglas de rigor:
- Solo se citan fuentes de la carpeta del proyecto, verificadas (autores, año, DOI).
- «No reportado» = no aparece en el trabajo publicado.
- Los parámetros del protocolo son DECISIONES DE DISEÑO, no resultados. Donde un
  parámetro proviene de un trabajo publicado, se cita ese trabajo.
- El cartel no afirma ventaja, eficiencia ni alternativa frente al silicio: la energía
  y la latencia no son variables de este estudio y así se declara en «Límites».
"""

URL_SITIO = "https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/"
URL_REFERENCIAS = URL_SITIO + "referencias.html"

TITULO = "Hacia un sistema híbrido biológico-electrónico:"
SUBTITULO = "planteamiento de una solución para el procesamiento adaptativo de datos"
AUTORES = "Erika Yunuen Calderón Vázquez"
ADSCRIPCION = ("Maestría en Innovación en Tecnologías de la Información (MITI), Universidad Tecnológica de Morelia, "
               "Morelia, Michoacán, México")
MATERIA = "Transformación digital · Docente: Dr. José Luis Cendejas Valdez"

# Banda de calificación: va bajo el título, en negativo, imposible de pasar por alto.
BANDA = ("ESTUDIO DE VIABILIDAD EXPERIMENTAL · NO PRESENTA RESULTADOS NI DEMUESTRA ADAPTACIÓN, "
         "EFICIENCIA O VENTAJA FRENTE AL SILICIO")

# Clave de color reducida a tres canales: electrónica, tejido vivo y decisión humana.
CLAVE_COLOR = [("blue", "Electrónica: estímulo y registro"), ("violet", "Tejido vivo"),
               ("orange", "Decisión humana")]

RESUMEN = (
    "<b>Pregunta:</b> ¿puede un organoide de prosencéfalo sobre HD-MEA, con la capa de lectura entrenada antes de la "
    "deriva y después congelada, recuperar una exactitud predefinida tras una deriva concreta, antes que comparadores "
    "adecuados y sin que la mejora provenga de la lectura ni de las decisiones del operador?<br>"
    "Este cartel presenta <b>el diseño de ese experimento</b>: tarea, comparadores, criterio de éxito, criterios ciegos "
    "de exclusión y análisis prerregistrado. <b>No presenta resultados</b>: en este trabajo ningún organoide ha "
    "clasificado nada. La evidencia previa muestra adaptación en circuito cerrado con cultivos 2D (Kagan et al., 2022) "
    "y cómputo de reservorio con organoides, donde bloquear la plasticidad frenó la mejora (Cai et al., 2023); ninguno "
    "de los dos reportó latencia ni energía. El aporte es un plan falsable, no un sistema."
)

PREGUNTA_CAJA = ("¿Recupera el organoide en circuito cerrado una exactitud predefinida tras una deriva concreta, "
                 "<b>sin reentrenar su lectura</b>, antes que sus controles y no peor que una red artificial "
                 "reentrenada en línea?")
NO_SE_AFIRMA = ("<b>Lo que este cartel no afirma:</b> que el sistema sea más rápido, más eficiente, más barato o una "
                "alternativa al silicio; que exista aprendizaje; que el resultado se extienda a datos reales.")

CASO = [
    "<b>Caso de uso:</b> flujos de sensores cuya distribución cambia con el tiempo (deriva). Un clasificador fijo pierde "
    "exactitud y reentrenarlo exige datos etiquetados, tiempo y energía.",
    "<b>Contexto:</b> las redes vivas sobre MEA son un modelo de laboratorio establecido (Cerina, Piastra y Frega, 2023); "
    "la electrónica neuromórfica persigue el mismo fin con materiales (Krauhausen et al., 2024). Revisiones: "
    "Halužan Vasle y Moškon (2024); Talavera y Ulmann (2025).",
]

CONCEPTOS = [
    ("Actividad", "disparos registrados"),
    ("Plasticidad", "cambio medido en conexiones o respuestas"),
    ("Adaptación", "mejora del desempeño tras un cambio"),
    ("Aprendizaje", "mejora que persiste sin retroalimentación"),
]
CADENA = ("<b>Cadena causal supuesta:</b> plasticidad → cambio de la dinámica de la red → recuperación de la exactitud. "
          "Solo el primer eslabón tiene evidencia publicada, y es <b>indirecta</b>: la plasticidad funcional aumentó "
          "durante el juego (Kagan et al., 2022) y bloquearla frenó la mejora (Cai et al., 2023). Los eslabones 2 y 3 "
          "son exactamente lo que este experimento pone a prueba. La retroalimentación cambia por sí misma la dinámica "
          "(Buckley y Toyoizumi, 2018; Habibollahi et al., 2023): por eso el brazo B es obligatorio.")

FOTOS = [
    ("A", "assets/img/kagan2022_fig2G_sem_hud.png", "Neuronas sobre electrodos HD-MEA"),
    ("B", "assets/img/jordan2024_fig1C_organoide_sem_hud.png", "Organoide (≈ 500 µm)"),
    ("C", "assets/img/jordan2024_fig1D_organoide_mea_hud.png", "Organoide sobre MEA"),
]
FOTOS_PIE = ("<b>Figura 1.</b> El sustrato que se mide: neuronas sobre electrodos (A) y organoides de ≈ 500 µm (B, C). "
             "Cada cultivo es distinto; por eso el lote entra en el análisis como fuente de variación. "
             "(A) Kagan et al. (2022); (B, C) Jordan et al. (2024). CC BY 4.0, imágenes tramadas.")

# ---------------------------------------------------------------- método
PILARES = [
    ("violet", "matraz", "Tejido vivo y soporte", "Organoides de prosencéfalo de hiPSC con perfusión y control de temperatura, pH y CO₂."),
    ("blue", "chip", "Interfaz HD-MEA", "Chip CMOS tipo MaxOne (Kagan et al., 2022): los mismos electrodos estimulan y registran."),
    ("blue", "espiga", "Codificación y lectura", "Valores → pulsos por tasa; tasas por electrodo → clase. Sin separación de espigas."),
    ("orange", "bucle", "Circuito cerrado", "Lectura congelada; retroalimentación según acierto (Chao, Bakkum y Potter, 2008; Tafazoli et al., 2020)."),
]
TERMINOS = [
    ("Codificación por tasa", "convertir cada valor en una frecuencia de estímulo (rate coding)."),
    ("Lectura congelada", "los pesos del clasificador se fijan antes de la deriva y no se vuelven a tocar."),
    ("Reservorio", "sistema dinámico que transforma la entrada; solo se entrena la lectura (Cai et al., 2023)."),
    ("Principio de energía libre", "marco interpretativo, no mecanismo demostrado: en DishBrain fallar produce estímulo "
                                   "aleatorio y acertar, predecible (Kagan et al., 2022)."),
]

# ---------------------------------------------------------------- diseño experimental
HIPOTESIS = [
    ("H1 · primaria", "Con la lectura congelada, el circuito cerrado <b>(A)</b> alcanza el umbral de recuperación en "
                      "<b>menos ventanas</b> que el mismo cultivo sin retroalimentación <b>(B)</b>."),
    ("H2 · decisiva", "El tiempo de recuperación de <b>A</b> no es peor que el de la red artificial reentrenada en línea "
                      "<b>(E)</b> por más de un margen preespecificado."),
]
HIPOTESIS_NOTA = ("Si <b>H1</b> se cumple y <b>H2</b> no, el resultado es adaptación biológica <b>sin relevancia "
                  "práctica</b>, y así debe reportarse. <b>E es el comparador principal</b>, no una referencia de adorno.")
RECUPERACION = ("<b>«Recuperación»:</b> la exactitud balanceada, calculada sobre una ventana deslizante de 20 ventanas "
                "consecutivas, alcanza o supera el <b>90 % de la mediana previa a la deriva del mismo organoide</b> y se "
                "mantiene 10 ventanas seguidas. La línea base es esa mediana por organoide, no un valor global. "
                "El umbral del 30 % del pulso de prueba se mide contra la respuesta del mismo organoide al inicio de la sesión.")

BRAZOS = [
    ("A", "Circuito cerrado: retroalimentación según acierto."),
    ("B", "Mismo cultivo y estímulo idéntico, sin retroalimentación: controla la plasticidad inducida por estimular."),
    ("C", "Sin estímulo: controla la deriva de la señal y del equipo."),
    ("D", "Red artificial congelada: referencia inferior; empeora por construcción."),
    ("E", "Red artificial reentrenada en línea: <b>comparador principal</b>; fija el estándar a igualar."),
]
BRAZOS_NOTA = ("<b>D no demuestra nada por sí sola:</b> una red congelada pierde exactitud porque se congeló. "
               "La comparación que decide la relevancia es <b>A frente a E</b>.")

ANALISIS = [
    ("Resultado", "número de ventanas hasta la recuperación, con <b>censura a la derecha</b>."),
    ("Censura", "si el organoide no alcanza el umbral al terminar las 5 sesiones, si muere, si pierde el criterio de "
                "actividad o si falla el equipo. Las corridas censuradas <b>se conservan</b>: no se reemplazan."),
    ("Modelo", "riesgos proporcionales de Cox con fragilidad compartida por lote y organoide; curvas de "
               "Kaplan–Meier por brazo. Un modelo lineal mixto no corresponde: el desenlace es un tiempo censurado."),
    ("Error tipo I", "α = 0,05 con corrección de Holm para las dos comparaciones preespecificadas (A–B y A–E)."),
    ("Muestra y attrition", "12 organoides (3 lotes × 4); 5 sesiones de 20 min. Con una attrition esperada del 30 % "
                            "quedan ≈ 8 unidades por brazo."),
    ("Potencia", "con ≈ 16 eventos por comparación, la aproximación estándar de la prueba de rangos logarítmicos sitúa "
                 "el efecto mínimo detectable en una razón de riesgo ≈ 4 (α 0,05 bilateral, potencia 0,8). Un efecto así "
                 "es implausible: <b>el estudio es de viabilidad, no confirmatorio</b>, y un resultado nulo no refuta la hipótesis."),
    ("Prerregistro", "hipótesis, criterios, modelo y código se depositan antes de recibir el primer organoide."),
    ("Ética", "hiPSC con consentimiento y procedencia documentados; comité de ética; datos y código abiertos "
              "(Milford, Shaw y Starke, 2023; Boyd et al., 2026)."),
]

# ---------------------------------------------------------------- especificación técnica (decisiones de diseño)
ESPEC = [
    ("Línea celular", "organoides de prosencéfalo derivados de células madre neurales de hiPSC, según el protocolo de "
                      "Jordan et al. (2024)."),
    ("Maduración", "uso entre las semanas 10 y 14 de diferenciación; medio renovado cada semana (Jordan et al., 2024)."),
    ("Caracterización previa", "diámetro, actividad espontánea e impedancia por electrodo, registrados antes de asignar el brazo."),
    ("Interfaz", "HD-MEA CMOS tipo MaxOne (Kagan et al., 2022); 8 electrodos de entrada y 8 de salida fijados antes de "
                 "la primera sesión y no modificados después."),
    ("Codificación", "por tasa: 4–40 Hz proporcional al valor del canal, amplitud 75 mV (Kagan et al., 2022)."),
    ("Retroalimentación", "acierto → estímulo predecible (100 Hz, 100 ms); error → estímulo aleatorio (5 Hz, 150 mV, "
                          "sitios al azar), como en Kagan et al. (2022)."),
    ("Detección de espigas", "filtro pasa-altas de 100 Hz y umbral <b>T = 6 × mediana(σ)</b> (Jordan et al., 2024); se "
                             "descarta la ventana de artefacto posterior a cada pulso."),
    ("Separación de espigas", "<b>no se realiza.</b> La lectura usa tasas por electrodo, no unidades aisladas: así se "
                              "elimina una fuente de decisión humana."),
    ("Calibración de la lectura", "regresión logística multinomial entrenada <b>solo</b> con ventanas previas a la deriva "
                                  "del mismo organoide; validación cruzada por bloques; se registran pesos y semilla."),
    ("Congelación", "los pesos se publican con fecha y hash antes de la primera ventana con deriva. Cualquier "
                    "reentrenamiento invalida la corrida."),
    ("Pulso de prueba", "tren bifásico de 20 Hz durante 500 ms (Jordan et al., 2024) al inicio y al final de cada sesión; "
                        "mide el acoplamiento, no el desempeño."),
    ("Datos", "series sintéticas de 8 canales y 2 clases; deriva abrupta y gradual en momentos conocidos; ventanas de 1 s."),
]

MODELOS = [
    ("propuesta", "Propuesta"),
    ("dishbrain", "DishBrain"),
    ("brainoware", "Brainoware"),
    ("neuroplatform", "Neuroplatform"),
]
MODELO_CAPAS = [
    ("ink", "1 Substrato CMOS y microfluídica"),
    ("blue", "2 HD-MEA (estímulo y registro)"),
    ("violet", "3 Organoide vivo"),
    ("blue", "4 Biocámara: perfusión, T, CO₂, pH"),
    ("orange", "5 Software y decisión humana"),
]
MODELO_PIE = ("<b>Figura 3.</b> Modelo <b>conceptual</b>, no a escala y <b>sin evidencia experimental</b>: muestra cómo se "
              "conectan los componentes de la tabla de especificación, no que funcionen. Las cinco capas están "
              "etiquetadas en la leyenda; el cartel impreso se entiende sin escanear nada.")

# ---------------------------------------------------------------- control de sesgo
SUPERVISION = [
    ("Seguridad · no ciega", "cuida el cultivo: perfusión, temperatura, pH, CO₂. Puede pausar o terminar una corrida por "
                             "bienestar del cultivo o fallo del equipo. <b>No ve el brazo asignado ni el desempeño.</b>"),
    ("Científica · ciega", "aplica los criterios de inclusión y exclusión sobre datos anonimizados, sin etiqueta de brazo "
                           "y antes de ver el desenlace. <b>No tiene acceso al cultivo ni al equipo.</b>"),
    ("Auditoría", "cada decisión queda en una bitácora de solo añadir: fecha, criterio invocado y persona. Se publica con los datos."),
    ("Sensibilidad", "el resultado se recalcula incluyendo todas las corridas excluidas. <b>Si la conclusión cambia, se "
                     "reporta como no concluyente.</b>"),
]
CRITERIOS = [
    ("Inclusión", "≥ 8 electrodos con actividad espontánea y diámetro dentro del rango del lote, verificado antes de asignar el brazo."),
    ("Excluir ventana", "ventana dentro del artefacto de estímulo, o saturación del amplificador."),
    ("Excluir sesión", "> 20 % de ventanas excluidas, o pulso de prueba inicial fuera del rango del organoide."),
    ("Fallo de corrida", "caída > 30 % del pulso de prueba respecto al inicio de la sesión, confirmada por la supervisión ciega."),
    ("Terminación", "pérdida del criterio de actividad en dos sesiones consecutivas, o fin de las 5 sesiones."),
]
TRABAJADOR_REQ = ["Electrofisiología", "Cultivo celular", "Bioestadística", "Programación"]

# ---------------------------------------------------------------- evidencia vs. diseño
TABLA_COLS = [("dishbrain", "DishBrain", "Kagan et al., 2022"), ("brainoware", "Brainoware", "Cai et al., 2023"),
              ("propuesta", "Este cartel", "decisiones de diseño")]
TABLA = [
    ("Resultados", "Publicados y revisados por pares", "Publicados y revisados por pares",
     "[NR:Ninguno: no se ha ejecutado]"),
    ("Material biológico", "Cultivo 2D, neuronas de ratón y de hiPSC", "Organoide cerebral 3D humano",
     "Organoides de prosencéfalo de hiPSC"),
    ("Interfaz", "HD-MEA MaxOne (Maxwell Biosystems)", "HD-MEA", "HD-MEA CMOS tipo MaxOne"),
    ("Paradigma", "Circuito cerrado; retroalimentación predecible o aleatoria", "Reservorio; solo se entrena la lectura",
     "Circuito cerrado; lectura congelada"),
    ("Tarea", "Pong simulado", "Tareas como reconocimiento de voz", "Clasificar series sintéticas con deriva"),
    ("Plasticidad", "Funcional: aumentó en juego frente a reposo", "Bloquearla frenó la mejora con el entrenamiento",
     "Se mediría: pulso de prueba antes y después"),
    ("Adaptación", "Mejor desempeño con retroalimentación que en controles", "Mejora de la lectura con el entrenamiento",
     "Variable por medir: ventanas hasta recuperar"),
    ("Latencia", "[NR:No reportada]", "[NR:No reportada]", "[NR:Fuera del estudio]"),
    ("Energía", "[NR:No reportada]", "[NR:No reportada]", "[NR:Fuera del estudio]"),
    ("Rol humano", "Diseña entorno y retroalimentación", "Entrena la capa de lectura",
     "Dos supervisiones separadas, con bitácora"),
]
INFRA = ("<b>Infraestructura, no evidencia de cómputo:</b> Neuroplatform mantiene 16 organoides en 4 MEA con acceso "
         "remoto y vida útil de hasta unos 100 días (Jordan et al., 2024). Sirve como referencia de soporte vital.")

# ---------------------------------------------------------------- límites y conclusión
LIMITES = [
    "<b>La energía y la latencia no son variables de este estudio.</b> No se miden como primarias; por eso el cartel no "
    "afirma —ni insinúa— ventaja, eficiencia o alternativa frente al silicio. Medirlas es condición previa a cualquier comparación.",
    "<b>La tarea es sintética y binaria.</b> Un resultado positivo no se extrapola a datos reales, a más clases ni a otros tipos de deriva.",
    "<b>La plasticidad se mediría de forma indirecta</b> (pulso de prueba). El mecanismo no queda demostrado: solo se "
    "pone a prueba su consecuencia esperada.",
    "<b>El costo de operación es alto:</b> cultivo, perfusión, control ambiental, chip y personal especializado. Nada en este diseño lo reduce.",
    "<b>Validez interna, no externa.</b> 12 organoides de 3 lotes en un laboratorio; sin réplica independiente no hay generalización.",
]
CONCLUSION = ("Este cartel <b>propone una prueba; no demuestra un principio</b>. Con la evidencia disponible no se puede "
              "afirmar que una red neuronal viva se re-adapte a la deriva sin reentrenar su lectura. Lo que sí se puede "
              "hacer —y es lo que aquí se presenta— es diseñar el experimento que lo decida, con un comparador exigente, "
              "criterios ciegos y un límite explícito de interpretación.")
FRACASO = ("<b>Qué refutaría la propuesta:</b> que <b>A</b> no difiera de <b>B</b> (la retroalimentación no aporta); que "
           "<b>C</b> recupere igual (era deriva del equipo); o que <b>A</b> quede muy por debajo de <b>E</b> con un costo "
           "mucho mayor (adaptación sin relevancia).")
LINEAS_FUTURAS = ["Medir energía y latencia del bucle completo",
                  "Réplica externa del mismo protocolo",
                  "Tarea no sintética, con más de dos clases"]

# Bibliografía (Harvard, todos los autores). Solo artículos de la carpeta del proyecto, verificados.
REFERENCIAS = [
    {"texto": "Boyd, J.L., Jensen, E.A., Jensen, A.M. and Lipshitz, N. (2026) ‘Views on the distribution of consciousness "
              "influence ethical judgements toward brain organoids as biological computers: an exploratory study’, "
              "<i>Neuroscience of Consciousness</i>, 2026(1), niag023. doi: 10.1093/nc/niag023.", "doi": "10.1093/nc/niag023"},
    {"texto": "Buckley, C.L. and Toyoizumi, T. (2018) ‘A theory of how active behavior stabilises neural activity: neural gain "
              "modulation by closed-loop environmental feedback’, <i>PLoS Computational Biology</i>, 14(1), e1005926. "
              "doi: 10.1371/journal.pcbi.1005926.", "doi": "10.1371/journal.pcbi.1005926"},
    {"texto": "Cai, H., Ao, Z., Tian, C., Wu, Z., Liu, H., Tchieu, J., Gu, M., Mackie, K. and Guo, F. (2023) ‘Brain organoid "
              "reservoir computing for artificial intelligence’, <i>Nature Electronics</i>, 6, pp. 1032–1039. "
              "doi: 10.1038/s41928-023-01069-w.", "doi": "10.1038/s41928-023-01069-w"},
    {"texto": "Cerina, M., Piastra, M.C. and Frega, M. (2023) ‘The potential of in vitro neuronal networks cultured on micro "
              "electrode arrays for biomedical research’, <i>Progress in Biomedical Engineering</i>, 5, 032002. "
              "doi: 10.1088/2516-1091/acce12.", "doi": "10.1088/2516-1091/acce12"},
    {"texto": "Chao, Z.C., Bakkum, D.J. and Potter, S.M. (2008) ‘Shaping embodied neural networks for adaptive goal-directed "
              "behavior’, <i>PLoS Computational Biology</i>, 4(3), e1000042. doi: 10.1371/journal.pcbi.1000042.",
     "doi": "10.1371/journal.pcbi.1000042"},
    {"texto": "Habibollahi, F., Kagan, B.J., Burkitt, A.N. and French, C. (2023) ‘Critical dynamics arise during structured "
              "information presentation within embodied in vitro neuronal networks’, <i>Nature Communications</i>, 14, 5287. "
              "doi: 10.1038/s41467-023-41020-3.", "doi": "10.1038/s41467-023-41020-3"},
    {"texto": "Halužan Vasle, A. and Moškon, M. (2024) ‘Synthetic biological neural networks: from current implementations to "
              "future perspectives’, <i>BioSystems</i>, 237, 105164. doi: 10.1016/j.biosystems.2024.105164.",
     "doi": "10.1016/j.biosystems.2024.105164"},
    {"texto": "Jordan, F.D., Kutter, M., Comby, J.-M., Brozzi, F. and Kurtys, E. (2024) ‘Open and remotely accessible "
              "Neuroplatform for research in wetware computing’, <i>Frontiers in Artificial Intelligence</i>, 7, 1376042. "
              "doi: 10.3389/frai.2024.1376042.", "doi": "10.3389/frai.2024.1376042"},
    {"texto": "Kagan, B.J., Kitchen, A.C., Tran, N.T., Habibollahi, F., Khajehnejad, M., Parker, B.J., Bhat, A., Rollo, B., "
              "Razi, A. and Friston, K.J. (2022) ‘In vitro neurons learn and exhibit sentience when embodied in a simulated "
              "game-world’, <i>Neuron</i>, 110(23), pp. 3952–3969. doi: 10.1016/j.neuron.2022.09.001.",
     "doi": "10.1016/j.neuron.2022.09.001"},
    {"texto": "Krauhausen, I., Coen, C.-T., Spolaor, S., Gkoupidenis, P. and van de Burgt, Y. (2024) ‘Brain-inspired organic "
              "electronics: merging neuromorphic computing and bioelectronics using conductive polymers’, <i>Advanced "
              "Functional Materials</i>, 34, 2307729. doi: 10.1002/adfm.202307729.", "doi": "10.1002/adfm.202307729"},
    {"texto": "Milford, S.R., Shaw, D. and Starke, G. (2023) ‘Playing brains: the ethical challenges posed by silicon sentience "
              "and hybrid intelligence in DishBrain’, <i>Science and Engineering Ethics</i>, 29, 38. "
              "doi: 10.1007/s11948-023-00457-x.", "doi": "10.1007/s11948-023-00457-x"},
    {"texto": "Tafazoli, S., MacDowell, C.J., Che, Z., Letai, K.C., Steinhardt, C.R. and Buschman, T.J. (2020) ‘Learning to "
              "control the brain through adaptive closed-loop patterned stimulation’, <i>Journal of Neural Engineering</i>, "
              "17, 056007. doi: 10.1088/1741-2552/abb860.", "doi": "10.1088/1741-2552/abb860"},
    {"texto": "Talavera, Y. and Ulmann, B. (2025) ‘Brain organoid computing – an overview’, <i>arXiv</i>, 2503.19770v2. "
              "Disponible en: https://arxiv.org/abs/2503.19770.", "url": "https://arxiv.org/abs/2503.19770"},
]

CREDITOS_FIGURAS = [
    ("Neuronas sobre electrodos (Fig. 1A)", "Kagan et al. (2022), Figura 2G; imagen tramada", "CC BY 4.0"),
    ("Organoide al microscopio electrónico (Fig. 1B)", "Jordan et al. (2024), Figura 1C; imagen tramada", "CC BY 4.0"),
    ("Organoide sobre MEA (Fig. 1C)", "Jordan et al. (2024), Figura 1D; imagen tramada", "CC BY 4.0"),
    ("Modelos 3D y diagramas", "Elaboración propia a partir de las referencias", "—"),
]
