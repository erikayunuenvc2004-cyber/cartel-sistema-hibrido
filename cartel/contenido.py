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

TITULO = "Readaptación de una red neuronal viva ante la deriva de datos"
SUBTITULO = "Diseño experimental de viabilidad con lectura congelada"
AUTORES = "Erika Yunuen Calderón Vázquez"
ADSCRIPCION = ("Maestría en Innovación en Tecnologías de la Información (MITI), Universidad Tecnológica de Morelia, "
               "Morelia, Michoacán, México")
MATERIA = "Transformación digital · Docente: Dr. José Luis Cendejas Valdez"

# Leyenda de carácter del trabajo (la usa la guía de estudio; en el cartel va dentro del resumen).
BANDA = ("PROPUESTA DE DISEÑO EXPERIMENTAL · SIN RESULTADOS · NO SE DEMUESTRA ADAPTACIÓN, "
         "EFICIENCIA NI VENTAJA FRENTE AL SILICIO")

# ------------------------------------------------------------------------------------------------
# Texto del cartel, con la estructura del cartel de ejemplo del curso: encabezados en línea
# («Resumen.-»), prosa continua a dos columnas, figuras y tablas numeradas y citas numéricas.
# Las citas se escriben [@clave] o [@clave1;@clave2]; el número se asigna por orden de aparición.
# ------------------------------------------------------------------------------------------------

RESUMEN = (
    "Los clasificadores pierden exactitud cuando la distribución de los datos cambia después del entrenamiento, "
    "fenómeno conocido como deriva de datos, cuya corrección habitual es el reentrenamiento. En el presente trabajo "
    "se propone un diseño experimental para evaluar si un organoide cerebral humano, acoplado en circuito cerrado a "
    "una matriz de microelectrodos de alta densidad (HD-MEA), recupera su exactitud ante una deriva controlada sin "
    "que se modifique el clasificador que interpreta su actividad. El diseño compara cinco condiciones, define a "
    "priori el criterio de recuperación y analiza el tiempo hasta la recuperación con modelos de supervivencia. Al "
    "tratarse de una propuesta metodológica, no se reportan resultados ni se afirma ventaja alguna frente al cómputo "
    "en silicio."
)
PALABRAS_CLAVE = "Biocomputación, organoides cerebrales, deriva de datos, circuito cerrado, HD-MEA, lectura congelada."

REVISION = [
    "La biocomputación con tejido neuronal vivo se ha propuesto como un campo de investigación propio, denominado "
    "inteligencia organoide [@smirnova2023], y cuenta con revisiones recientes sobre sus implementaciones y "
    "perspectivas [@haluzan2024;@talavera2025]. En paralelo, la computación neuromórfica explora sustratos "
    "artificiales inspirados en el cerebro, como la electrónica orgánica [@krauhausen2024].",

    "Las redes neuronales cultivadas sobre matrices de microelectrodos (MEA) constituyen un modelo experimental "
    "consolidado [@cerina2023]. Chao et al. [@chao2008] mostraron que la estimulación en circuito cerrado permite "
    "moldear el comportamiento de redes cultivadas acopladas a un entorno, y Tafazoli et al. [@tafazoli2020] "
    "emplearon estimulación adaptativa en circuito cerrado para controlar la actividad cerebral. Desde la teoría, "
    "Buckley y Toyoizumi [@buckley2018] propusieron que la retroalimentación del entorno estabiliza la actividad "
    "neuronal mediante la modulación de la ganancia.",

    "Kagan et al. [@kagan2022] documentaron una mejora del desempeño de cultivos neuronales en circuito cerrado "
    "durante un juego simulado, y Habibollahi et al. [@habibollahi2023] observaron dinámica crítica en esas redes al "
    "presentarles información estructurada. Cai et al. [@cai2023] emplearon organoides como reservorio y reportaron "
    "que el bloqueo de la plasticidad atenúa la mejora. Ninguno de estos trabajos reporta latencia ni consumo "
    "energético, ni evalúa la respuesta del sistema ante una deriva de los datos.",

    "En este trabajo se distinguen cuatro conceptos: la <i>actividad</i>, entendida como los potenciales de acción "
    "registrados; la <i>plasticidad</i>, como la modificación de conexiones o respuestas; la <i>adaptación</i>, como "
    "la recuperación del desempeño tras un cambio, y el <i>aprendizaje</i>, como una mejora persistente sin "
    "retroalimentación. Se plantea que la actividad induce plasticidad y que esta permite la adaptación. La actividad "
    "cuenta con evidencia sólida y la plasticidad con evidencia parcial, mientras que la adaptación es la hipótesis "
    "que se somete a prueba. El sustrato biológico considerado se muestra en la figura 1.",
]

FOTOS = [
    ("A", "assets/img/kagan2022_fig2G_sem_hud.png", "Neuronas sobre electrodos"),
    ("B", "assets/img/jordan2024_fig1C_organoide_sem_hud.png", "Organoide (≈ 500 µm)"),
    ("C", "assets/img/jordan2024_fig1D_organoide_mea_hud.png", "Organoide sobre MEA"),
]
FIGURA1 = ("Figura 1. Sustrato biológico del estudio: (A) neuronas sobre electrodos [@kagan2022]; (B) organoide "
           "cerebral y (C) organoide sobre MEA [@jordan2024]. Licencia CC BY 4.0.")

METODO = [
    "La investigación es de tipo 1) <b>experimental</b>, 2) <b>prospectiva</b>, 3) <b>controlada con asignación "
    "aleatoria</b> y 4) <b>de viabilidad</b>. La pregunta que la orienta es la siguiente: <i>¿puede un organoide "
    "cerebral operado en circuito cerrado recuperar una exactitud predefinida tras una deriva controlada, sin "
    "reentrenamiento de la lectura, en menos tiempo que sus controles y con un desempeño no inferior al de una red "
    "artificial reentrenada en línea?</i>",

    "Se plantean dos hipótesis. <b>H1</b> (exploratoria): el circuito cerrado (brazo A) alcanza el umbral de "
    "recuperación en menos ventanas que el mismo cultivo sin retroalimentación (brazo B). <b>H2</b> (no "
    "inferioridad): el brazo A no es inferior a la red reentrenada en línea (brazo E), es decir, el límite superior "
    "del intervalo de confianza del 95 % de la razón de riesgo no excede 1,5. Las condiciones del diseño se resumen "
    "en la tabla 1.",
]
TABLA1 = "Tabla 1. Brazos experimentales del diseño."
BRAZOS = [
    ("A", "Organoide en circuito cerrado con retroalimentación", "Condición experimental"),
    ("B", "Mismo estímulo, sin retroalimentación", "Control de contingencia (H1)"),
    ("C", "Organoide sin estímulo", "Control de deriva instrumental"),
    ("D", "Red neuronal artificial con pesos congelados", "Magnitud de la deriva"),
    ("E", "Red neuronal artificial reentrenada en línea", "Comparador principal (H2)"),
]
METODO_BUCLE = ("Cada ensayo sigue el bucle de la figura 2: los datos se codifican como frecuencias de estímulo, el "
                "organoide responde, la lectura congelada clasifica su actividad y la retroalimentación es predecible "
                "ante un acierto y aleatoria ante un error, como en Kagan et al. [@kagan2022]. Las especificaciones "
                "del sistema se presentan en la tabla 2 y su arquitectura, en la figura 3.")
FIGURA2 = "Figura 2. Bucle cerrado propuesto en seis pasos."

TABLA2 = "Tabla 2. Especificaciones del sistema propuesto."
ESPEC = [
    ("Material biológico", "Organoides de prosencéfalo derivados de hiPSC, entre las semanas 10 y 14 [@jordan2024]."),
    ("Interfaz", "HD-MEA CMOS tipo MaxOne, con electrodos que estimulan y registran [@kagan2022]."),
    ("Codificación", "Por tasa, de 4 a 40 Hz, con amplitud de 75 mV [@kagan2022]."),
    ("Espigas", "Umbral T = 6 × mediana(σ) [@jordan2024] y conteo por electrodo, sin separación de espigas."),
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
FIGURA3 = ("Figura 3. Modelo conceptual de la arquitectura propuesta, sin escala ni validación experimental: "
           "1) sustrato CMOS y microfluídica, 2) HD-MEA, 3) organoide, 4) biocámara con control de perfusión, "
           "temperatura, CO₂ y pH, y 5) software y supervisión humana.")

ANALISIS = [
    "Un organoide se considera recuperado cuando su exactitud balanceada, en una ventana deslizante de 20 ventanas, "
    "alcanza al menos el 90 % de su mediana previa a la deriva y se mantiene durante 10 ventanas. El desenlace es el "
    "número de ventanas hasta la recuperación, con censura por la derecha, y se analiza con un modelo de riesgos "
    "proporcionales de Cox con fragilidad por lote y organoide, junto con curvas de Kaplan–Meier por brazo "
    "(α = 0,05, corrección de Holm). La fragilidad por lote atiende la variabilidad entre organoides, que pueden "
    "formar una diversidad celular reproducible [@velasco2019], aunque el estrés celular del cultivo altera la "
    "especificación de subtipos [@bhaduri2020]. La muestra es de doce organoides, en tres lotes de cuatro, con cinco "
    "sesiones cada uno; las hipótesis, los criterios y el código se prerregistran.",

    "Para controlar el sesgo se separan dos funciones: una supervisión de seguridad, no ciega, que mantiene el "
    "cultivo sin conocer el brazo ni el desempeño, y una supervisión científica, ciega, que aplica los criterios de "
    "exclusión sobre datos anonimizados. El uso de células de origen humano requiere consentimiento documentado y la "
    "aprobación de un comité de ética [@milford2023;@boyd2026].",
]

RESULTADOS = (
    "Al tratarse de un diseño no ejecutado, no se reportan resultados. Con cerca de 16 eventos por comparación, el "
    "efecto mínimo detectable corresponde a una razón de riesgo próxima a 4; por ello, un resultado positivo no "
    "confirmaría la hipótesis, sino que justificaría una réplica con potencia adecuada, y un resultado nulo no la "
    "refutaría. Si se confirma H1 pero no H2, se concluirá que existe adaptación sin relevancia práctica. La tabla 3 "
    "compara la evidencia publicada con las variables que el diseño propone medir."
)
TABLA3 = "Tabla 3. Evidencia publicada frente a las variables del diseño propuesto."
TABLA_COLS = [("dishbrain", "DishBrain", "[@kagan2022]"), ("brainoware", "Brainoware", "[@cai2023]"),
              ("propuesta", "Propuesta", "diseño sin ejecutar")]
TABLA = [
    ("Material", "Cultivo 2D de neuronas", "Organoide 3D humano", "Organoides de hiPSC"),
    ("Interfaz", "HD-MEA MaxOne", "HD-MEA", "HD-MEA CMOS tipo MaxOne"),
    ("Paradigma", "Circuito cerrado", "Cómputo de reservorio", "Circuito cerrado con lectura congelada"),
    ("Tarea", "Pong simulado", "Reconocimiento de voz", "Series sintéticas con deriva"),
    ("Plasticidad", "Aumento durante la tarea", "Su bloqueo atenuó la mejora", "Se medirá con pulso de prueba"),
    ("Adaptación", "Mayor desempeño en circuito cerrado", "Mejora con el entrenamiento", "Tiempo hasta la recuperación"),
    ("Latencia", "No reportada", "No reportada", "Fuera del estudio"),
    ("Energía", "No reportada", "No reportada", "Fuera del estudio"),
]

CONCLUSIONES = (
    "Con la evidencia disponible no es posible afirmar que una red neuronal viva se readapte a la deriva de datos sin "
    "reentrenar su lectura. La contribución de este trabajo es un diseño experimental controlado, con criterios "
    "definidos a priori, que permitiría responder esa pregunta. Sus límites se declaran de antemano: la energía y la "
    "latencia quedan fuera del estudio, la tarea es sintética y binaria, y la plasticidad se mide de forma indirecta. "
    "Como trabajo futuro se plantean la medición de energía y latencia, una réplica externa con mayor potencia y la "
    "validación con datos reales."
)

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

# Bibliografía. «texto»: referencia completa (página web); «corta»: versión del cartel.
# El número de cada referencia sigue el orden de su primera cita en el cartel. Solo artículos de la carpeta del proyecto, verificados.
REFERENCIAS = [
    {"clave": "bhaduri2020", "corta": "Bhaduri, A. et al. (2020). Cell stress in cortical organoids impairs molecular subtype specification. <i>Nature</i>, 578(7793), 142–148.",
     "texto": "Bhaduri, A., Andrews, M.G., Mancia Leon, W., Jung, D., Shin, D., Allen, D., Jung, D., Schmunk, G., "
              "Haeussler, M., Salma, J., Pollen, A.A., Nowakowski, T.J. and Kriegstein, A.R. (2020) ‘Cell stress in cortical "
              "organoids impairs molecular subtype specification’, <i>Nature</i>, 578(7793), pp. 142–148. "
              "doi: 10.1038/s41586-020-1962-0.", "doi": "10.1038/s41586-020-1962-0"},
    {"clave": "boyd2026", "corta": "Boyd, J.L., Jensen, E.A., Jensen, A.M. y Lipshitz, N. (2026). Views on the distribution of consciousness influence ethical judgements toward brain organoids as biological computers. <i>Neuroscience of Consciousness</i>, 2026(1), niag023.",
     "texto": "Boyd, J.L., Jensen, E.A., Jensen, A.M. and Lipshitz, N. (2026) ‘Views on the distribution of consciousness "
              "influence ethical judgements toward brain organoids as biological computers: an exploratory study’, "
              "<i>Neuroscience of Consciousness</i>, 2026(1), niag023. doi: 10.1093/nc/niag023.", "doi": "10.1093/nc/niag023"},
    {"clave": "buckley2018", "corta": "Buckley, C.L. y Toyoizumi, T. (2018). A theory of how active behavior stabilises neural activity: neural gain modulation by closed-loop environmental feedback. <i>PLoS Computational Biology</i>, 14(1), e1005926.",
     "texto": "Buckley, C.L. and Toyoizumi, T. (2018) ‘A theory of how active behavior stabilises neural activity: neural gain "
              "modulation by closed-loop environmental feedback’, <i>PLoS Computational Biology</i>, 14(1), e1005926. "
              "doi: 10.1371/journal.pcbi.1005926.", "doi": "10.1371/journal.pcbi.1005926"},
    {"clave": "cai2023", "corta": "Cai, H. et al. (2023). Brain organoid reservoir computing for artificial intelligence. <i>Nature Electronics</i>, 6, 1032–1039.",
     "texto": "Cai, H., Ao, Z., Tian, C., Wu, Z., Liu, H., Tchieu, J., Gu, M., Mackie, K. and Guo, F. (2023) ‘Brain organoid "
              "reservoir computing for artificial intelligence’, <i>Nature Electronics</i>, 6, pp. 1032–1039. "
              "doi: 10.1038/s41928-023-01069-w.", "doi": "10.1038/s41928-023-01069-w"},
    {"clave": "cerina2023", "corta": "Cerina, M., Piastra, M.C. y Frega, M. (2023). The potential of in vitro neuronal networks cultured on micro electrode arrays for biomedical research. <i>Progress in Biomedical Engineering</i>, 5, 032002.",
     "texto": "Cerina, M., Piastra, M.C. and Frega, M. (2023) ‘The potential of in vitro neuronal networks cultured on micro "
              "electrode arrays for biomedical research’, <i>Progress in Biomedical Engineering</i>, 5, 032002. "
              "doi: 10.1088/2516-1091/acce12.", "doi": "10.1088/2516-1091/acce12"},
    {"clave": "chao2008", "corta": "Chao, Z.C., Bakkum, D.J. y Potter, S.M. (2008). Shaping embodied neural networks for adaptive goal-directed behavior. <i>PLoS Computational Biology</i>, 4(3), e1000042.",
     "texto": "Chao, Z.C., Bakkum, D.J. and Potter, S.M. (2008) ‘Shaping embodied neural networks for adaptive goal-directed "
              "behavior’, <i>PLoS Computational Biology</i>, 4(3), e1000042. doi: 10.1371/journal.pcbi.1000042.",
     "doi": "10.1371/journal.pcbi.1000042"},
    {"clave": "habibollahi2023", "corta": "Habibollahi, F. et al. (2023). Critical dynamics arise during structured information presentation within embodied in vitro neuronal networks. <i>Nature Communications</i>, 14, 5287.",
     "texto": "Habibollahi, F., Kagan, B.J., Burkitt, A.N. and French, C. (2023) ‘Critical dynamics arise during structured "
              "information presentation within embodied in vitro neuronal networks’, <i>Nature Communications</i>, 14, 5287. "
              "doi: 10.1038/s41467-023-41020-3.", "doi": "10.1038/s41467-023-41020-3"},
    {"clave": "haluzan2024", "corta": "Halužan Vasle, A. y Moškon, M. (2024). Synthetic biological neural networks: from current implementations to future perspectives. <i>BioSystems</i>, 237, 105164.",
     "texto": "Halužan Vasle, A. and Moškon, M. (2024) ‘Synthetic biological neural networks: from current implementations to "
              "future perspectives’, <i>BioSystems</i>, 237, 105164. doi: 10.1016/j.biosystems.2024.105164.",
     "doi": "10.1016/j.biosystems.2024.105164"},
    {"clave": "jordan2024", "corta": "Jordan, F.D. et al. (2024). Open and remotely accessible Neuroplatform for research in wetware computing. <i>Frontiers in Artificial Intelligence</i>, 7, 1376042.",
     "texto": "Jordan, F.D., Kutter, M., Comby, J.-M., Brozzi, F. and Kurtys, E. (2024) ‘Open and remotely accessible "
              "Neuroplatform for research in wetware computing’, <i>Frontiers in Artificial Intelligence</i>, 7, 1376042. "
              "doi: 10.3389/frai.2024.1376042.", "doi": "10.3389/frai.2024.1376042"},
    {"clave": "kagan2022", "corta": "Kagan, B.J. et al. (2022). In vitro neurons learn and exhibit sentience when embodied in a simulated game-world. <i>Neuron</i>, 110(23), 3952–3969.",
     "texto": "Kagan, B.J., Kitchen, A.C., Tran, N.T., Habibollahi, F., Khajehnejad, M., Parker, B.J., Bhat, A., Rollo, B., "
              "Razi, A. and Friston, K.J. (2022) ‘In vitro neurons learn and exhibit sentience when embodied in a simulated "
              "game-world’, <i>Neuron</i>, 110(23), pp. 3952–3969. doi: 10.1016/j.neuron.2022.09.001.",
     "doi": "10.1016/j.neuron.2022.09.001"},
    {"clave": "krauhausen2024", "corta": "Krauhausen, I. et al. (2024). Brain-inspired organic electronics: merging neuromorphic computing and bioelectronics using conductive polymers. <i>Advanced Functional Materials</i>, 34, 2307729.",
     "texto": "Krauhausen, I., Coen, C.-T., Spolaor, S., Gkoupidenis, P. and van de Burgt, Y. (2024) ‘Brain-inspired organic "
              "electronics: merging neuromorphic computing and bioelectronics using conductive polymers’, <i>Advanced "
              "Functional Materials</i>, 34, 2307729. doi: 10.1002/adfm.202307729.", "doi": "10.1002/adfm.202307729"},
    {"clave": "milford2023", "corta": "Milford, S.R., Shaw, D. y Starke, G. (2023). Playing brains: the ethical challenges posed by silicon sentience and hybrid intelligence in DishBrain. <i>Science and Engineering Ethics</i>, 29, 38.",
     "texto": "Milford, S.R., Shaw, D. and Starke, G. (2023) ‘Playing brains: the ethical challenges posed by silicon sentience "
              "and hybrid intelligence in DishBrain’, <i>Science and Engineering Ethics</i>, 29, 38. "
              "doi: 10.1007/s11948-023-00457-x.", "doi": "10.1007/s11948-023-00457-x"},
    {"clave": "smirnova2023", "corta": "Smirnova, L. et al. (2023). Organoid intelligence (OI): the new frontier in biocomputing and intelligence-in-a-dish. <i>Frontiers in Science</i>, 1, 1017235.",
     "texto": "Smirnova, L., Caffo, B.S., Gracias, D.H., Huang, Q., Morales Pantoja, I.E., Tang, B., Zack, D.J., "
              "Berlinicke, C.A., Boyd, J.L., Harris, T.D., Johnson, E.C., Kagan, B.J., Kahn, J., Muotri, A.R., Paulhamus, "
              "B.L., Schwamborn, J.C., Plotkin, J., Szalay, A.S., Vogelstein, J.T., Worley, P.F. and Hartung, T. (2023) "
              "‘Organoid intelligence (OI): the new frontier in biocomputing and intelligence-in-a-dish’, <i>Frontiers in "
              "Science</i>, 1, 1017235. doi: 10.3389/fsci.2023.1017235.", "doi": "10.3389/fsci.2023.1017235"},
    {"clave": "tafazoli2020", "corta": "Tafazoli, S. et al. (2020). Learning to control the brain through adaptive closed-loop patterned stimulation. <i>Journal of Neural Engineering</i>, 17, 056007.",
     "texto": "Tafazoli, S., MacDowell, C.J., Che, Z., Letai, K.C., Steinhardt, C.R. and Buschman, T.J. (2020) ‘Learning to "
              "control the brain through adaptive closed-loop patterned stimulation’, <i>Journal of Neural Engineering</i>, "
              "17, 056007. doi: 10.1088/1741-2552/abb860.", "doi": "10.1088/1741-2552/abb860"},
    {"clave": "talavera2025", "corta": "Talavera, Y. y Ulmann, B. (2025). Brain organoid computing – an overview. <i>arXiv</i>, 2503.19770v2.",
     "texto": "Talavera, Y. and Ulmann, B. (2025) ‘Brain organoid computing – an overview’, <i>arXiv</i>, 2503.19770v2. "
              "Disponible en: https://arxiv.org/abs/2503.19770.", "url": "https://arxiv.org/abs/2503.19770"},
    {"clave": "velasco2019", "corta": "Velasco, S. et al. (2019). Individual brain organoids reproducibly form cell diversity of the human cerebral cortex. <i>Nature</i>, 570(7762), 523–527.",
     "texto": "Velasco, S., Kedaigle, A.J., Simmons, S.K., Nash, A., Rocha, M., Quadrato, G., Paulsen, B., Nguyen, L., "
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
