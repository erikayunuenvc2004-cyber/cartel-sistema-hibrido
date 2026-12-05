"""Contenido del cartel. Todo el texto vive aquí para editarlo sin tocar el diseño.

Reglas de rigor:
- Solo se citan fuentes de la carpeta del proyecto, verificadas (autores, año, DOI).
- «No reportado» = no aparece en el trabajo publicado.
- Los parámetros del diseño experimental son decisiones de la propuesta, no resultados.
"""

URL_SITIO = "https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/"
URL_REFERENCIAS = URL_SITIO + "referencias.html"

TITULO = "Hacia un sistema híbrido biológico-electrónico:"
SUBTITULO = "planteamiento de una solución para el procesamiento adaptativo de datos"
AUTORES = "Erika Yunuen Calderón Vázquez"
ADSCRIPCION = ("Maestría en Innovación en Tecnologías de la Información (MITI), Universidad Tecnológica de Morelia, "
               "Morelia, Michoacán, México")
MATERIA = "Transformación digital · Docente: Dr. José Luis Cendejas Valdez"

CLAVE_COLOR = [("blue", "Estímulo"), ("red", "Registro"), ("violet", "Tejido vivo"),
               ("green", "Soporte vital"), ("orange", "Decisión humana")]

RESUMEN = (
    "Los modelos entrenados en silicio pierden exactitud cuando la distribución de los datos cambia con el tiempo "
    "(deriva) y deben reentrenarse. Este trabajo revisa redes neuronales vivas (cultivos 2D y organoides 3D) "
    "acopladas a matrices de microelectrodos de alta densidad (HD-MEA) y propone un experimento en circuito cerrado "
    "para clasificar series temporales con deriva controlada. La evidencia muestra adaptación en circuito cerrado "
    "(Kagan et al., 2022) y cómputo de reservorio con organoides (Cai et al., 2023); la infraestructura ya permite "
    "acceso remoto (Jordan et al., 2024). Nadie ha comparado energía ni latencia frente al silicio. Hipótesis: con "
    "la lectura congelada, el sistema en circuito cerrado recupera su exactitud tras la deriva antes que sus "
    "controles. Es una propuesta por validar."
)

PROBLEMA = [
    "<b>Caso de uso:</b> flujos de sensores cuya distribución cambia (deriva). Un clasificador fijo pierde exactitud; "
    "reentrenarlo exige datos etiquetados, tiempo y energía.",
    "<b>Pregunta:</b> ¿una red neuronal viva en circuito cerrado se re-adapta a la deriva <b>sin reentrenar</b> su capa de lectura?",
    "<b>Contexto:</b> las redes vivas sobre MEA son un modelo de laboratorio establecido (Cerina, Piastra y Frega, 2023); "
    "la electrónica neuromórfica persigue el mismo fin con materiales (Krauhausen et al., 2024). Revisiones: "
    "Halužan Vasle y Moškon (2024); Talavera y Ulmann (2025).",
]
CONCEPTOS_NOTA = ("La retroalimentación cambia por sí misma la dinámica de la red (Buckley y Toyoizumi, 2018; "
                  "Habibollahi et al., 2023): por eso el control sin retroalimentación es obligatorio.")
CONCEPTOS = [  # separación explícita que pide la revisión
    ("Actividad", "disparos registrados"),
    ("Plasticidad", "cambio medido en conexiones o respuestas"),
    ("Adaptación", "mejora del desempeño tras un cambio"),
    ("Aprendizaje", "mejora que persiste sin retroalimentación"),
]
FOTOS = [  # imágenes CC BY 4.0 tomadas de los artículos originales (tramadas)
    ("A", "assets/img/kagan2022_fig2G_sem_hud.png", "Neuronas sobre electrodos HD-MEA"),
    ("B", "assets/img/jordan2024_fig1C_organoide_sem_hud.png", "Organoide (≈ 500 µm)"),
    ("C", "assets/img/jordan2024_fig1D_organoide_mea_hud.png", "Organoide sobre MEA"),
]
FOTOS_PIE = ("<b>Figura 1.</b> El sustrato que se mide: neuronas sobre electrodos (A) y organoides de ≈ 500 µm (B, C). "
             "Cada cultivo es distinto, por eso el diseño trata el lote como fuente de variación. "
             "(A) Kagan et al. (2022); (B, C) Jordan et al. (2024). CC BY 4.0, imágenes tramadas.")
ODS = ("<b>ODS 9, meta 9.5</b> (investigación y capacidad tecnológica). Mecanismo: protocolo, datos y código abiertos "
       "que otros laboratorios pueden repetir. Métrica: número de réplicas externas. ODS 7 solo si la energía resulta menor (aún no medida).")

OBJETIVO_QPC = [
    ("¿Qué?", "Evaluar si un organoide sobre HD-MEA en circuito cerrado se re-adapta a la deriva sin reentrenar la lectura."),
    ("¿Por qué?", "Los clasificadores fijos pierden exactitud con la deriva y reentrenarlos cuesta etiquetas y energía."),
    ("¿Cómo?", "Experimento controlado con cinco brazos, criterio de éxito previo y supervisión humana con reglas explícitas."),
]
HIPOTESIS = ("Con la lectura congelada, el circuito cerrado <b>(A)</b> recupera el 90 % de su exactitud previa a la deriva "
             "en <b>menos ventanas</b> que el mismo cultivo sin retroalimentación <b>(B)</b> y que una red artificial fija <b>(D)</b>.")
HIPOTESIS_VARS = [("Variable dependiente", "ventanas hasta recuperar ≥ 90 % de la exactitud balanceada"),
                  ("Comparadores", "B (sin retroalimentación) y D (red artificial fija)"),
                  ("Éxito", "A < B y A < D, p < 0,05 (Holm), en ≥ 2 de 3 lotes")]

DECISIONES = [  # (decisión, criterio) — criterios propuestos para el protocolo
    ("Incluir cultivo", "≥ 8 electrodos activos antes de la sesión"),
    ("Validar espiga", "cruce de 6 × mediana de σ (Jordan et al., 2024); se descarta la ventana tras cada pulso"),
    ("Marcar deriva de señal", "la respuesta al pulso de prueba cae > 30 %"),
    ("Pausar corrida", "temperatura, pH o CO₂ fuera del rango del protocolo"),
    ("Cambiar protocolo", "solo entre lotes, documentado y autorizado por la responsable"),
]
TRABAJADOR_REQ = ["Electrofisiología", "Cultivo celular", "Estadística", "Programación"]

PILARES = [
    ("green", "matraz", "Soporte vital", "Organoides de prosencéfalo de iPSC humanas con perfusión, temperatura, pH y CO₂."),
    ("blue", "chip", "Interfaz HD-MEA", "Chip CMOS tipo MaxOne (Kagan et al., 2022): estimula y registra."),
    ("red", "espiga", "Codificación y registro", "Valores → pulsos por frecuencia; detección y separación de espigas."),
    ("orange", "bucle", "Circuito cerrado", "Lectura calibrada y congelada; retroalimentación según acierto (Chao, Bakkum y Potter, 2008; Tafazoli et al., 2020)."),
]
TERMINOS = [
    ("Codificación en pulsos", "convertir cada valor en un patrón de estímulos (spike encoding)."),
    ("Separación de espigas", "asignar cada espiga registrada a una neurona (spike sorting)."),
    ("Reservorio", "sistema dinámico que transforma la entrada; solo se entrena la lectura."),
    ("Principio de energía libre", "la red tiende a volver predecible lo que recibe; en DishBrain fallar produce estímulo "
                                   "aleatorio y acertar, estímulo predecible (Kagan et al., 2022)."),
]

DISENO = [
    ("Datos", "series sintéticas de 8 canales y 2 clases; deriva abrupta y gradual en momentos conocidos; ventanas de 1 s."),
    ("Brazos", "<b>A</b> circuito cerrado · <b>B</b> sin retroalimentación · <b>C</b> sin estímulo · <b>D</b> red artificial fija · "
               "<b>E</b> red artificial reentrenada en línea (referencia superior)."),
    ("Línea base", "perceptrón multicapa 8-32-2 entrenado con los datos previos a la deriva; congelado en D, reentrenado por ventana en E."),
    ("Muestra", "12 organoides (3 lotes × 4); 5 sesiones de 20 min por organoide."),
    ("Análisis", "modelo lineal mixto (brazo fijo; lote y organoide aleatorios); α = 0,05 con corrección de Holm; plan prerregistrado."),
    ("Secundarias", "latencia del bucle (debe cerrar dentro de la ventana de 1 s) y energía del sistema completo, exploratoria."),
    ("Ética", "iPSC con consentimiento y procedencia documentados; comité de ética; datos y código abiertos "
              "(Milford, Shaw y Starke, 2023; Boyd et al., 2026)."),
]

MODELOS = [  # pestañas del visor 3D
    ("propuesta", "Propuesta"),
    ("dishbrain", "DishBrain"),
    ("brainoware", "Brainoware"),
    ("neuroplatform", "Neuroplatform"),
]
MODELO_CAPAS = [  # leyenda de la Figura 3 (de abajo hacia arriba)
    ("ink", "1 Substrato CMOS y microfluídica"),
    ("blue", "2 HD-MEA 3D (estímulo y registro)"),
    ("violet", "3 Organoide vivo (núcleo)"),
    ("green", "4 Biocámara: perfusión, T, CO₂, pH"),
    ("orange", "5 Software y panel de la investigadora"),
]

# Tabla: evidencia publicada frente a las decisiones de la propuesta. [NR:..] = no reportado.
TABLA_COLS = [("dishbrain", "DishBrain", "Kagan et al., 2022"), ("brainoware", "Brainoware", "Cai et al., 2023"),
              ("propuesta", "Propuesta", "decisiones de diseño")]
TABLA = [
    ("Material biológico", "Cultivo 2D, neuronas de ratón y de iPSC humanas", "Organoide cerebral 3D humano",
     "Organoides de prosencéfalo de iPSC humanas"),
    ("Interfaz", "HD-MEA MaxOne (Maxwell Biosystems)", "HD-MEA", "HD-MEA CMOS tipo MaxOne"),
    ("Paradigma", "Circuito cerrado; retroalimentación predecible o aleatoria", "Reservorio; solo se entrena la lectura",
     "Circuito cerrado; lectura congelada"),
    ("Tarea", "Pong simulado", "Tareas como reconocimiento de voz", "Clasificar series con deriva"),
    ("Plasticidad", "Funcional: aumentó en juego frente a reposo", "Bloquearla frenó la mejora con el entrenamiento",
     "Se mide: respuesta al pulso de prueba antes y después"),
    ("Adaptación", "Mejor desempeño con retroalimentación que en controles", "Mejora de la lectura con el entrenamiento",
     "Variable principal: ventanas hasta recuperar el 90 %"),
    ("Latencia", "[NR:No reportada]", "[NR:No reportada]", "Secundaria: cerrar en < 1 s"),
    ("Energía", "[NR:No reportada]", "[NR:No reportada]", "Exploratoria: sistema completo"),
    ("Rol humano", "Diseña entorno y retroalimentación", "Entrena la capa de lectura", "Decide con criterios (sección 04)"),
]
INFRA = ("<b>Infraestructura, no evidencia de cómputo:</b> Neuroplatform mantiene 16 organoides en 4 MEA con acceso remoto "
         "y vida útil de unos 100 días (Jordan et al., 2024). Sirve como referencia de soporte vital.")

CONCLUSIONES = [
    "La evidencia muestra <b>adaptación en circuito cerrado</b> y <b>reservorio con organoides</b>; no muestra inteligencia general.",
    "La plasticidad se ha medido de forma indirecta: aumenta durante el juego en DishBrain y, en Brainoware, bloquearla frena la mejora.",
    "Nadie ha comparado energía ni latencia frente al silicio; aquí son medidas secundarias, no la justificación.",
    "Aporte: una tarea, comparadores y un criterio de éxito definidos, con decisiones humanas explícitas.",
]
LINEAS_FUTURAS = ["Redes multi-organoide", "Interfaces blandas estables a largo plazo", "Estandarización ética y regulatoria"]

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
