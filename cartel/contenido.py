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

TITULO = "¿Se readapta una red neuronal viva a la deriva de datos?"
SUBTITULO = "Diseño experimental de viabilidad con lectura congelada"
AUTORES = "Erika Yunuen Calderón Vázquez"
ADSCRIPCION = ("Maestría en Innovación en Tecnologías de la Información (MITI), Universidad Tecnológica de Morelia, "
               "Morelia, Michoacán, México")
MATERIA = "Transformación digital · Docente: Dr. José Luis Cendejas Valdez"

# Banda de calificación: va bajo el título, en negativo, imposible de pasar por alto.
BANDA = ("PROPUESTA DE DISEÑO EXPERIMENTAL · SIN RESULTADOS · NO SE DEMUESTRA ADAPTACIÓN, "
         "EFICIENCIA NI VENTAJA FRENTE AL SILICIO")

# Clave de color reducida a tres canales: electrónica, tejido vivo y decisión humana.
CLAVE_COLOR = [("blue", "Electrónica: estímulo y registro"), ("violet", "Tejido vivo"),
               ("orange", "Decisión humana")]

RESUMEN = (
    "Los clasificadores pierden exactitud cuando la distribución de los datos se modifica después del entrenamiento, "
    "fenómeno conocido como deriva de datos, cuya corrección habitual es el reentrenamiento. Este trabajo propone un "
    "<b>diseño experimental</b> para evaluar si un organoide cerebral humano, acoplado en circuito cerrado a una matriz "
    "de microelectrodos, recupera su exactitud sin que se modifique el clasificador que interpreta su actividad. Al "
    "tratarse de una propuesta metodológica, <b>no se reportan resultados</b>."
)

PREGUNTA_CAJA = ("¿Puede un organoide cerebral operado en circuito cerrado recuperar una exactitud predefinida tras una "
                 "deriva controlada, <b>sin reentrenamiento de la lectura</b>, en menos tiempo que sus controles y con un "
                 "desempeño no inferior al de una red artificial reentrenada en línea?")
NO_SE_AFIRMA = ("<b>Alcance.</b> El trabajo no sostiene que el sustrato biológico supere al silicio en velocidad o "
                "eficiencia, no evalúa aprendizaje y no pretende generalizar sus conclusiones a datos reales.")
CASO = ("<b>Antecedentes.</b> Las redes neuronales cultivadas sobre matrices de microelectrodos (MEA) constituyen un "
        "modelo experimental consolidado (Cerina, Piastra y Frega, 2023). Kagan et al. (2022) documentaron una mejora "
        "del desempeño de cultivos neuronales en circuito cerrado, y Cai et al. (2023) observaron que el bloqueo de la "
        "plasticidad atenúa la mejora de organoides empleados como reservorio. Ninguno de estos estudios reporta "
        "latencia ni consumo energético.")

CONCEPTOS = [
    ("Actividad", "potenciales de acción registrados"),
    ("Plasticidad", "modificación de conexiones o respuestas"),
    ("Adaptación", "recuperación del desempeño tras un cambio"),
    ("Aprendizaje", "mejora persistente sin retroalimentación"),
]
CADENA = ("<b>Cadena causal propuesta.</b> Se plantea que la actividad induce plasticidad y que esta, a su vez, permite "
          "la adaptación. La actividad cuenta con evidencia sólida y la plasticidad con evidencia parcial, mientras que "
          "la adaptación constituye la hipótesis que el experimento somete a prueba.")

FOTOS = [
    ("A", "assets/img/kagan2022_fig2G_sem_hud.png", "Neuronas sobre electrodos"),
    ("B", "assets/img/jordan2024_fig1C_organoide_sem_hud.png", "Organoide (≈ 500 µm)"),
    ("C", "assets/img/jordan2024_fig1D_organoide_mea_hud.png", "Organoide sobre MEA"),
]
FOTOS_PIE = ("<b>Figura 1.</b> Sustrato biológico del estudio. (A) Kagan et al. (2022); (B, C) Jordan et al. (2024). "
             "Licencia CC BY 4.0; imágenes tramadas.")

# ---------------------------------------------------------------- método
PILARES = [
    ("violet", "matraz", "Tejido vivo", "Organoides de prosencéfalo derivados de hiPSC, mantenidos con perfusión y control ambiental."),
    ("blue", "chip", "Interfaz HD-MEA", "Chip CMOS tipo MaxOne, cuyos electrodos estimulan y registran."),
    ("blue", "espiga", "Codificación", "Cada valor se traduce en una frecuencia de pulsos, y las tasas de salida, en una clase."),
    ("orange", "bucle", "Circuito cerrado", "La lectura permanece congelada y la retroalimentación depende del acierto."),
]

# ---------------------------------------------------------------- diseño experimental
HIPOTESIS = [
    ("H1 (exploratoria)", "El circuito cerrado <b>(A)</b> alcanza el umbral de recuperación en <b>menos ventanas</b> "
                          "que el mismo cultivo sin retroalimentación <b>(B)</b>."),
    ("H2 (no inferioridad)", "El brazo <b>A</b> no es inferior a la red reentrenada en línea <b>(E)</b>, es decir, el "
                             "límite superior del IC 95 % de la razón de riesgo no excede <b>1,5</b>."),
]
HIPOTESIS_NOTA = ("El brazo E constituye el comparador principal. El brazo D (red congelada) se degrada por construcción "
                  "y solo permite cuantificar la magnitud de la deriva. Si se confirma H1 pero no H2, se concluirá que "
                  "existe adaptación <b>sin relevancia práctica</b>.")
RECUPERACION = ("<b>Criterio de recuperación.</b> Un organoide se considera recuperado cuando su exactitud balanceada, en "
                "una ventana deslizante de 20 ventanas, alcanza al menos el 90 % de su mediana previa a la deriva y se "
                "mantiene durante 10 ventanas. Una caída posterior se registra como recuperación transitoria y no se "
                "contabiliza como evento.")

BRAZOS = [
    ("A", "Circuito cerrado con retroalimentación."),
    ("B", "Mismo estímulo, sin retroalimentación."),
    ("C", "Sin estímulo; controla la deriva instrumental."),
    ("D", "Red neuronal artificial con pesos congelados."),
    ("E", "Red neuronal artificial reentrenada en línea."),
]

ANALISIS = [
    ("Desenlace", "Número de ventanas hasta la recuperación, con censura por la derecha; las corridas censuradas se conservan."),
    ("Modelo", "Riesgos proporcionales de Cox con fragilidad por lote y organoide, y curvas de Kaplan–Meier por brazo (α = 0,05, corrección de Holm)."),
    ("Muestra", "Doce organoides (tres lotes de cuatro) y cinco sesiones; con una atrición del 30 % se esperan ≈ 16 eventos por comparación."),
    ("Prerregistro", "Las hipótesis, los criterios, el margen y el código se depositan antes de iniciar el estudio."),
]
POTENCIA = ("<b>Limitación de potencia declarada a priori.</b> Con ≈ 16 eventos, el efecto mínimo detectable corresponde "
            "a una razón de riesgo cercana a 4, poco plausible en sistemas biológicos. En consecuencia, <b>un resultado "
            "positivo no confirmaría la hipótesis</b>, sino que justificaría una réplica con potencia adecuada, y <b>un "
            "resultado nulo no la refutaría</b>. La conclusión válida se limita a la viabilidad del protocolo.")

SUPERVISION = [
    ("Supervisión de seguridad (no ciega)", "Mantiene el cultivo y puede interrumpir una sesión, sin conocer el brazo ni el desempeño."),
    ("Supervisión científica (ciega)", "Aplica los criterios sobre datos anonimizados antes del desenlace y no interviene en el cultivo."),
]
SUPERVISION_NOTA = ("Las decisiones se registran en una bitácora de solo adición. El análisis de sensibilidad incluye las "
                    "corridas excluidas; si la conclusión cambia, el resultado se reporta como no concluyente.")

# ---------------------------------------------------------------- componentes (resumen; detalle en el QR)
ESPEC = [
    ("Material biológico", "Organoides de prosencéfalo derivados de hiPSC, entre las semanas 10 y 14 (Jordan et al., 2024)."),
    ("Codificación", "Por tasa, de 4 a 40 Hz, con amplitud de 75 mV (Kagan et al., 2022)."),
    ("Espigas", "Detección por umbral T = 6 × mediana(σ) (Jordan et al., 2024) y conteo por electrodo, sin separación de espigas."),
    ("Lectura", "Regresión logística entrenada antes de la deriva, con pesos congelados y publicados con hash."),
    ("Datos", "Series sintéticas de ocho canales y dos clases, segmentadas en ventanas de 1 s."),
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
    ("orange", "5 Software y supervisión humana"),
]
MODELO_PIE = ("<b>Figura 3.</b> Modelo <b>conceptual</b> de la arquitectura propuesta, sin escala ni validación experimental.")

# ---------------------------------------------------------------- evidencia vs. diseño
TABLA_COLS = [("dishbrain", "DishBrain", "Kagan et al., 2022"), ("brainoware", "Brainoware", "Cai et al., 2023"),
              ("propuesta", "Propuesta", "diseño sin ejecutar")]
TABLA = [
    ("Resultados", "Publicados", "Publicados", "[NR:Sin resultados (no ejecutado)]"),
    ("Material", "Cultivo 2D de neuronas", "Organoide 3D humano", "Organoides de hiPSC"),
    ("Interfaz", "HD-MEA MaxOne", "HD-MEA", "HD-MEA CMOS tipo MaxOne"),
    ("Paradigma", "Circuito cerrado", "Cómputo de reservorio", "Circuito cerrado con lectura congelada"),
    ("Tarea", "Pong simulado", "Reconocimiento de voz", "Series sintéticas con deriva"),
    ("Plasticidad", "Aumento durante la tarea", "Su bloqueo atenuó la mejora", "Se medirá con pulso de prueba"),
    ("Adaptación", "Mayor desempeño en circuito cerrado", "Mejora con el entrenamiento", "Se medirá como tiempo hasta la recuperación"),
    ("Latencia", "[NR:No reportada]", "[NR:No reportada]", "[NR:Fuera del estudio]"),
    ("Energía", "[NR:No reportada]", "[NR:No reportada]", "[NR:Fuera del estudio]"),
    ("Rol humano", "Diseño del entorno", "Entrenamiento de la lectura", "Dos supervisiones independientes"),
]
INFRA = ("La Neuroplatform se incluye como referencia de infraestructura y no como evidencia de cómputo: mantiene 16 "
         "organoides en 4 MEA con una viabilidad de hasta ≈ 100 días (Jordan et al., 2024).")

# ---------------------------------------------------------------- límites y conclusión
LIMITES = [
    "La energía y la latencia quedan fuera del estudio, por lo que no se afirma ventaja alguna frente al silicio.",
    "El diseño carece de potencia confirmatoria; un resultado positivo tendría carácter preliminar y requeriría réplica.",
    "La tarea es sintética y binaria, de modo que sus resultados no son extrapolables a datos reales ni a más clases.",
    "La plasticidad se mide de forma indirecta, por lo que el mecanismo subyacente no quedaría demostrado.",
]
CONCLUSION = ("Con la evidencia disponible no es posible afirmar que una red neuronal viva se readapte a la deriva de "
              "datos sin reentrenar su lectura. La contribución de este trabajo consiste en un diseño experimental "
              "controlado, con criterios definidos a priori, que permitiría responder esa pregunta.")
LINEAS_FUTURAS = ["Medición de energía y latencia", "Réplica externa con mayor potencia", "Validación con datos reales"]

# ---------------------------------------------------------------- protocolo completo (solo en la página del QR)
PROTOCOLO = [
    ("Material biológico y cultivo", [
        ("Línea celular", "organoides de prosencéfalo derivados de células madre neurales de hiPSC, según el protocolo de Jordan et al. (2024)."),
        ("Maduración", "uso entre las semanas 10 y 14 de diferenciación; medio renovado cada semana."),
        ("Caracterización previa", "diámetro, actividad espontánea e impedancia por electrodo, registrados antes de asignar el brazo."),
    ]),
    ("Interfaz y estimulación", [
        ("Interfaz", "HD-MEA CMOS tipo MaxOne (Kagan et al., 2022); 8 electrodos de entrada y 8 de salida fijados antes de la primera sesión."),
        ("Codificación", "por tasa: 4–40 Hz proporcional al valor del canal, amplitud 75 mV (Kagan et al., 2022)."),
        ("Retroalimentación", "acierto → estímulo predecible (100 Hz, 100 ms); error → estímulo aleatorio (5 Hz, 150 mV, sitios al azar), como en Kagan et al. (2022)."),
        ("Control de inespecificidad", "el brazo B recibe el mismo estímulo sin contingencia. Además se preespecifican tasa basal y respuesta al pulso de prueba como métricas fisiológicas, para distinguir adaptación de habituación, fatiga o cambios de excitabilidad."),
        ("Pulso de prueba", "tren bifásico de 20 Hz durante 500 ms (Jordan et al., 2024) al inicio y al final de cada sesión."),
    ]),
    ("Registro y lectura", [
        ("Detección de espigas", "filtro pasa-altas de 100 Hz y umbral T = 6 × mediana(σ) (Jordan et al., 2024); se descarta la ventana de artefacto posterior a cada pulso."),
        ("Separación de espigas", "no se realiza. La lectura usa tasas por electrodo, no unidades aisladas: así se elimina una fuente de decisión humana."),
        ("Calibración", "regresión logística multinomial entrenada solo con ventanas previas a la deriva del mismo organoide; validación cruzada por bloques; se registran pesos y semilla."),
        ("Congelación", "los pesos se publican con fecha y hash antes de la primera ventana con deriva. Cualquier reentrenamiento invalida la corrida."),
    ]),
    ("Desenlace y análisis", [
        ("Recuperación", "exactitud balanceada en ventana deslizante de 20 ventanas ≥ 90 % de la mediana previa a la deriva del mismo organoide, sostenida 10 ventanas. Los valores 20 y 10 son convenciones preespecificadas: 20 ventanas suavizan el ruido de una serie de 1 s por ventana y 10 exigen persistencia. Si la exactitud cae de nuevo tras alcanzar el umbral, se registra como recuperación transitoria y no cuenta como evento."),
        ("Censura", "no alcanzar el umbral al terminar las 5 sesiones, muerte del cultivo, pérdida del criterio de actividad o fallo del equipo. Las corridas censuradas se conservan en el análisis."),
        ("Modelo", "riesgos proporcionales de Cox con fragilidad compartida por lote y organoide; curvas de Kaplan–Meier por brazo; α = 0,05 con corrección de Holm para A–B y A–E."),
        ("Margen de no inferioridad (H2)", "razón de riesgo de 1,5 como límite superior del intervalo de confianza del 95 %. El margen se fija antes de medir y corresponde a una diferencia que, de ser mayor, haría al sistema biológico claramente peor que la red reentrenada."),
        ("Potencia", "con ≈ 16 eventos por comparación, la aproximación estándar de la prueba de rangos logarítmicos (α 0,05 bilateral, potencia 0,8) sitúa el efecto mínimo detectable en una razón de riesgo ≈ 4. El estudio es de viabilidad: un resultado positivo es evidencia preliminar que exige réplica y un resultado nulo no refuta la hipótesis."),
        ("Tres niveles de conclusión", "1) viabilidad: ¿puede ejecutarse el protocolo de forma reproducible y permanece estable la lectura congelada? 2) señal preliminar: ¿hay una diferencia direccional entre A y B? 3) confirmación: requiere una réplica con potencia suficiente. Este estudio solo aspira al primer nivel y, con reservas, al segundo."),
    ]),
    ("Control de sesgo", [
        ("Supervisión de seguridad (no ciega)", "cuida el cultivo: perfusión, temperatura, pH, CO₂. Puede pausar o terminar una corrida por bienestar del cultivo o fallo del equipo. No ve el brazo asignado ni el desempeño."),
        ("Supervisión científica (ciega)", "aplica los criterios de inclusión y exclusión sobre datos anonimizados, sin etiqueta de brazo y antes de ver el desenlace. No tiene acceso al cultivo ni al equipo."),
        ("Inclusión", "≥ 8 electrodos con actividad espontánea y diámetro dentro del rango del lote, verificado antes de asignar el brazo."),
        ("Excluir ventana", "ventana dentro del artefacto de estímulo, o saturación del amplificador."),
        ("Excluir sesión", "> 20 % de ventanas excluidas, o pulso de prueba inicial fuera del rango del organoide."),
        ("Fallo de corrida", "caída > 30 % del pulso de prueba respecto al inicio de la sesión, confirmada por la supervisión ciega."),
        ("Terminación", "pérdida del criterio de actividad en dos sesiones consecutivas, o fin de las 5 sesiones."),
        ("Auditoría y sensibilidad", "cada decisión queda en una bitácora de solo añadir, publicada con los datos. El resultado se recalcula incluyendo todas las corridas excluidas; si la conclusión cambia, se reporta como no concluyente."),
    ]),
    ("Ética", [
        ("Procedencia", "hiPSC con consentimiento y procedencia documentados; aprobación de comité de ética; datos y código abiertos (Milford, Shaw y Starke, 2023; Boyd et al., 2026)."),
    ]),
]

TERMINOS = [
    ("Codificación por tasa", "convertir cada valor en una frecuencia de estímulo (rate coding)."),
    ("Lectura congelada", "los pesos del clasificador se fijan antes de la deriva y no se vuelven a tocar."),
    ("Reservorio", "sistema dinámico que transforma la entrada; solo se entrena la lectura (Cai et al., 2023)."),
    ("Principio de energía libre", "marco interpretativo, no mecanismo demostrado: en DishBrain fallar produce estímulo "
                                   "aleatorio y acertar, predecible (Kagan et al., 2022)."),
]

# Bibliografía (Harvard, todos los autores). Solo artículos de la carpeta del proyecto, verificados.
REFERENCIAS = [
    {"texto": "Bhaduri, A., Andrews, M.G., Mancia Leon, W., Jung, D., Shin, D., Allen, D., Jung, D., Schmunk, G., "
              "Haeussler, M., Salma, J., Pollen, A.A., Nowakowski, T.J. and Kriegstein, A.R. (2020) ‘Cell stress in cortical "
              "organoids impairs molecular subtype specification’, <i>Nature</i>, 578(7793), pp. 142–148. "
              "doi: 10.1038/s41586-020-1962-0.", "doi": "10.1038/s41586-020-1962-0"},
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
    {"texto": "Smirnova, L., Caffo, B.S., Gracias, D.H., Huang, Q., Morales Pantoja, I.E., Tang, B., Zack, D.J., "
              "Berlinicke, C.A., Boyd, J.L., Harris, T.D., Johnson, E.C., Kagan, B.J., Kahn, J., Muotri, A.R., Paulhamus, "
              "B.L., Schwamborn, J.C., Plotkin, J., Szalay, A.S., Vogelstein, J.T., Worley, P.F. and Hartung, T. (2023) "
              "‘Organoid intelligence (OI): the new frontier in biocomputing and intelligence-in-a-dish’, <i>Frontiers in "
              "Science</i>, 1, 1017235. doi: 10.3389/fsci.2023.1017235.", "doi": "10.3389/fsci.2023.1017235"},
    {"texto": "Tafazoli, S., MacDowell, C.J., Che, Z., Letai, K.C., Steinhardt, C.R. and Buschman, T.J. (2020) ‘Learning to "
              "control the brain through adaptive closed-loop patterned stimulation’, <i>Journal of Neural Engineering</i>, "
              "17, 056007. doi: 10.1088/1741-2552/abb860.", "doi": "10.1088/1741-2552/abb860"},
    {"texto": "Talavera, Y. and Ulmann, B. (2025) ‘Brain organoid computing – an overview’, <i>arXiv</i>, 2503.19770v2. "
              "Disponible en: https://arxiv.org/abs/2503.19770.", "url": "https://arxiv.org/abs/2503.19770"},
    {"texto": "Velasco, S., Kedaigle, A.J., Simmons, S.K., Nash, A., Rocha, M., Quadrato, G., Paulsen, B., Nguyen, L., "
              "Adiconis, X., Regev, A., Levin, J.Z. and Arlotta, P. (2019) ‘Individual brain organoids reproducibly form cell "
              "diversity of the human cerebral cortex’, <i>Nature</i>, 570(7762), pp. 523–527. "
              "doi: 10.1038/s41586-019-1289-x.", "doi": "10.1038/s41586-019-1289-x"},
]

CREDITOS_FIGURAS = [
    ("Neuronas sobre electrodos (Fig. 1A)", "Kagan et al. (2022), Figura 2G; imagen tramada", "CC BY 4.0"),
    ("Organoide al microscopio electrónico (Fig. 1B)", "Jordan et al. (2024), Figura 1C; imagen tramada", "CC BY 4.0"),
    ("Organoide sobre MEA (Fig. 1C)", "Jordan et al. (2024), Figura 1D; imagen tramada", "CC BY 4.0"),
    ("Modelos 3D y diagramas", "Elaboración propia a partir de las referencias", "—"),
    ("Expedientes interactivos (solo en pantalla)", "Fotos de Wikimedia Commons y videos de YouTube de sus canales originales; el crédito y la licencia van en cada ficha. Animaciones: elaboración propia", "Varias"),
]
