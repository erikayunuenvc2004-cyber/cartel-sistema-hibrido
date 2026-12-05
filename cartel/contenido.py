"""Contenido del cartel. Todo el texto vive aquí para editarlo sin tocar el diseño.

Reglas de rigor del brief:
- Solo las 3 referencias listadas.
- «No reportado» = no aparece en el trabajo publicado; «A medir» = pendiente en la propuesta.
- Los resultados esperados son hipótesis, no hallazgos.
"""

URL_SITIO = "https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/"
URL_REFERENCIAS = URL_SITIO + "referencias.html"

TITULO = "Hacia un sistema híbrido biológico-electrónico:"
SUBTITULO = "planteamiento de una solución para el procesamiento adaptativo de datos"
AUTORES = "Erika Yunuen Calderón Vázquez"
ADSCRIPCION = ("Maestría en Innovación en Tecnologías de la Información (MITI), Universidad Tecnológica de Morelia, "
               "Morelia, Michoacán, México")
MATERIA = "Transformación digital · Docente: Dr. José Luis Cendejas Valdez"

ABSTRACT = (
    "Silicon architectures separate memory and computation, and changing data streams often require "
    "retraining. This work reviews the literature on living neural networks (2D cultures and 3D organoids) "
    "coupled to high-density microelectrode arrays (HD-MEAs) and proposes a closed-loop framework for adaptive "
    "data processing. Evidence (Kagan et al., 2022; Cai et al., 2023; Jordan et al., 2024) shows closed-loop "
    "adaptation, organoid-based reservoir computing and stable remote access. Energy and latency advantages "
    "have been proposed but not demonstrated comparatively. The proposal is a hypothesis to be validated; "
    "reproducibility, signal stability and ethical governance remain open."
)

INTRO = [
    "Von Neumann architectures separate memory and compute, with memory-wall and power limits for dynamic data.",
    "Living neuronal networks show self-organization and plasticity <i>in vitro</i>, but this does not by itself prove useful computation.",
    "The knowledge worker supervises, interprets and validates; the system is not an autonomous black box.",
]
HIPOTESIS = ("A closed-loop HD-MEA/organoid system under human validation may support adaptive processing; "
             "energy gains are to be measured.")
ODS_NOTA = "Alignment with SDGs (potential contribution, not a result):"
ODS = [("9", "Innovation and infrastructure", False),
       ("7", "Energy, only if efficiency is demonstrated", True),
       ("3", "Health research tools", False)]

FOTOS = [  # imágenes CC BY 4.0 tomadas de los artículos originales
    ("A", "assets/img/kagan2022_fig2G_sem_hud.png", "Neuronas sobre HD-MEA (microscopía electrónica)"),
    ("B", "assets/img/jordan2024_fig1C_organoide_sem_hud.png", "Organoide de prosencéfalo (≈ 500 µm)"),
    ("C", "assets/img/jordan2024_fig1D_organoide_mea_hud.png", "Organoide sobre una MEA"),
]
FOTOS_PIE = ("<b>Figura 1.</b> Cómo se ven las redes neuronales vivas sobre electrodos. "
             "(A) Kagan et al. (2022), Fig. 2G. (B, C) Jordan et al. (2024), Fig. 1C–D. CC BY 4.0; imágenes adaptadas (tramado).")

OBJETIVO = ("Plantear un sistema híbrido de circuito cerrado con neuronas vivas sobre HD-MEA para evaluar si "
            "aporta adaptación útil al procesamiento de datos, con métricas, controles y supervisión humana definidos.")
OBJETIVO_QPC = [("¿Qué?", "Un sistema híbrido de circuito cerrado con neuronas vivas sobre HD-MEA."),
                ("¿Por qué?", "Para evaluar si aporta adaptación útil al procesamiento de datos."),
                ("¿Cómo?", "Con métricas, controles y supervisión humana definidos.")]

TRABAJADOR = [("protocolo", "Diseña protocolo y estímulos"),
              ("cultivo", "Prepara y supervisa cultivos"),
              ("chip", "Configura MEA y software"),
              ("senal", "Interpreta señales y valida"),
              ("decision", "Decide descarte o ajuste"),
              ("equipo", "Trabaja en tiempo real en un equipo multidisciplinario")]
TRABAJADOR_REQ = ["Electrofisiología", "Cultivo celular", "Estadística", "Programación"]

PILARES = [
    ("green", "matraz", "Cultivo y soporte microfluídico",
     "Neuronas (iPSC o primarias) u organoides; perfusión, temperatura, pH y gases."),
    ("blue", "chip", "Interfaz HD-MEA (CMOS)",
     "Estimulación y registro bidireccional; especificaciones «a seleccionar»."),
    ("red", "espiga", "Spike encoding y spike sorting",
     "Codificación por tasa o temporal; detección, unidades y series de disparo."),
    ("orange", "bucle", "Bucle cerrado supervisado",
     "Controles: sin estímulo, sin retroalimentación y línea base con red artificial."),
]

MODELOS = [  # pestañas del visor 3D
    ("propuesta", "Propuesta"),
    ("dishbrain", "DishBrain"),
    ("brainoware", "Brainoware"),
    ("neuroplatform", "Neuroplatform"),
]
MODELO_CAPAS = [  # leyenda de la Figura 3 (de abajo hacia arriba)
    ("ink", "Substrato CMOS y microfluídica"),
    ("blue", "HD-MEA 3D (estimulación/registro)"),
    ("violet", "Organoide neuronal vivo 3D (núcleo)"),
    ("green", "Biocámara: perfusión, temperatura, CO₂, pH"),
    ("orange", "GUI de software y panel del investigador"),
]

EVIDENCIA = [
    ("dishbrain", "DishBrain", "Kagan et al., 2022",
     "Cultivo 2D en HD-MEA que juega Pong simulado: adaptación en circuito cerrado."),
    ("brainoware", "Brainoware", "Cai et al., 2023",
     "Organoide 3D como reservorio; solo se entrena la lectura (p. ej., voz)."),
    ("neuroplatform", "Neuroplatform", "Jordan et al., 2024",
     "16 organoides en 4 MEA con acceso remoto; vida útil de ~100 días."),
]

# Tabla comparativa. Marcas: [NR] no reportado · [AM] a medir · [VF] verificar · [TBD] por definir
TABLA = [
    ("Modelo biológico", "Cultivo 2D, neuronas de ratón y de iPSC humanas", "Organoide cerebral 3D humano", "Organoide 3D, [TBD:a definir]"),
    ("Interfaz hardware", "HD-MEA MaxOne (Maxwell Biosystems)", "HD-MEA [VF:verificar]", "HD-MEA, [TBD:a seleccionar]"),
    ("Paradigma computacional", "Circuito cerrado, principio de energía libre", "Reservorio con lectura entrenada", "Circuito cerrado supervisado"),
    ("Aplicación demostrada", "Pong simulado", "Tareas como reconoci&shy;miento de voz", "[TBD:Por definir]"),
    ("Latencia (ms)", "[NR:No reportada]", "[NR:No reportada]", "[AM:A medir]"),
    ("Eficiencia energética (pJ/fJ por op)", "[NR:No reportada]", "[NR:No reportada]", "[AM:A medir]"),
    ("Plasticidad sináptica", "Adaptación en circuito cerrado", "Discutida; la lectura es artificial", "[TBD:A evaluar]"),
    ("Tiempo de vida útil", "[VF:Ver artículo]", "[VF:Ver artículo]", "[AM:A medir]"),
    ("Rol del investigador", "Diseña entorno y retro&shy;alimentación", "Entrena la capa de lectura", "Supervisa, valida y decide"),
]

CONCLUSIONES = [
    "La evidencia respalda <b>adaptación en circuito cerrado</b> y <b>reservorio con organoides</b>, no inteligencia general.",
    "El valor del factor humano está en la interpretación y validación de señales no deterministas.",
    "Falta medir energía y latencia frente al silicio y frente a una red artificial.",
]
LINEAS_FUTURAS = ["Redes multi-organoide", "Interfaces blandas biocompatibles estables a largo plazo",
                  "Estandarización ética y regulatoria"]

REFERENCIAS = [
    {"texto": "Cai, H., Ao, Z., Tian, C., Wu, Z., Liu, H. et al. (2023) ‘Brain organoid reservoir computing for "
              "artificial intelligence’, <i>Nature Electronics</i>, 6, pp. 1032–1039. doi: 10.1038/s41928-023-01069-w.",
     "doi": "10.1038/s41928-023-01069-w"},
    {"texto": "Jordan, F.D. et al. (2024) ‘Open and remotely accessible Neuroplatform for research in wetware "
              "computing’, <i>Frontiers in Artificial Intelligence</i>, 7, 1376042. doi: 10.3389/frai.2024.1376042.",
     "doi": "10.3389/frai.2024.1376042"},
    {"texto": "Kagan, B.J., Kitchen, A.C., Tran, N.T., Habibollahi, F., Khajehnejad, M., Parker, B.J., Bhat, A., "
              "Rollo, B., Razi, A. and Friston, K.J. (2022) ‘In vitro neurons learn and exhibit sentience when "
              "embodied in a simulated game-world’, <i>Neuron</i>, 110(23), pp. 3952–3969. doi: 10.1016/j.neuron.2022.09.001.",
     "doi": "10.1016/j.neuron.2022.09.001"},
]

CREDITOS_FIGURAS = [
    ("Neuronas sobre HD-MEA (Fig. 1A del cartel)", "Kagan et al. (2022), Figura 2G", "CC BY 4.0"),
    ("Organoide al microscopio electrónico (Fig. 1B)", "Jordan et al. (2024), Figura 1C", "CC BY 4.0"),
    ("Organoide sobre MEA (Fig. 1C)", "Jordan et al. (2024), Figura 1D", "CC BY 4.0"),
    ("Modelos 3D y diagramas", "Elaboración propia a partir de las referencias", "—"),
]
