"""Expedientes interactivos del cartel (solo en pantalla; el PDF no cambia).

Cada zona del cartel marcada con data-exp="<clave>" abre una «carpeta» lateral con más detalle:
quién lo hizo, por qué importa aquí, fotos reales, videos y animaciones.

Reglas de rigor (las mismas del cartel):
- Los datos de los estudios salen de las referencias del cartel; las cifras de equipo, de la ficha del fabricante.
- Las animaciones marcadas como ILUSTRACIÓN no son datos: muestran cómo se leería un resultado.
- Los videos son de sus canales originales (YouTube, incrustados); el crédito va debajo de cada uno.
- Las fotos externas son de Wikimedia Commons con licencia libre; el crédito va en cada pie.
"""

COMMONS = "https://commons.wikimedia.org/wiki/"


def _wm(archivo, ancho=1280):
    """URL de miniatura de Wikimedia Commons (se carga desde Commons, no se copia al repositorio)."""
    import hashlib
    import urllib.parse
    nombre = archivo.replace(" ", "_")
    h = hashlib.md5(nombre.encode("utf-8")).hexdigest()
    q = urllib.parse.quote(nombre)
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{ancho}px-{q}"


def img(src, pie, credito, enlace=None):
    return {"src": src, "pie": pie, "credito": credito, "enlace": enlace}


def video(yt, titulo, canal, dur, nota=""):
    return {"tipo": "video", "yt": yt, "titulo": titulo, "canal": canal, "dur": dur, "nota": nota}


def texto(titulo, html):
    return {"tipo": "texto", "titulo": titulo, "html": html}


def ficha(titulo, filas):
    return {"tipo": "ficha", "titulo": titulo, "filas": filas}


def fotos(titulo, items):
    return {"tipo": "fotos", "titulo": titulo, "items": items}


def anim(nombre, titulo, pie, ilustracion=True):
    return {"tipo": "anim", "nombre": nombre, "titulo": titulo, "pie": pie, "ilustracion": ilustracion}


def modelo(clave, titulo, pie):
    return {"tipo": "modelo3d", "modelo": clave, "titulo": titulo, "pie": pie}


def aviso(html):
    return {"tipo": "aviso", "html": html}


# ---------------------------------------------------------------- imágenes
I_KAGAN_SEM = img("assets/img/kagan2022_fig2G_sem.png", "Neuronas cultivadas sobre los electrodos del HD-MEA, vistas al "
                  "microscopio electrónico de barrido.", "Kagan et al. (2022), Fig. 2G · CC BY 4.0")
I_KAGAN_SEM2 = img("assets/img/kagan2022_fig2EF_sem.png", "Cultivo sobre el chip: la rejilla cuadrada del fondo son los "
                   "electrodos; las flechas señalan cuerpos celulares y prolongaciones (escala 200 y 100 µm).",
                   "Kagan et al. (2022), Fig. 2E–F · CC BY 4.0")
I_KAGAN_F1 = img("assets/img/kagan2022_fig1_dishbrain.png", "La metodología de DishBrain: cultivo (humano por hiPSC o de "
                 "ratón), siembra en el chip HD-MEA y bucle cerrado con Pong. 1 estímulo predecible si acierta y aleatorio "
                 "si falla; 2 silencio; 3 sin retroalimentación; 4 reposo.", "Kagan et al. (2022), Fig. 1 · CC BY 4.0")
I_JORDAN_SEM = img("assets/img/jordan2024_fig1C_organoide_sem.png", "Organoide de prosencéfalo al microscopio electrónico "
                   "(≈ 500 µm de diámetro).", "Jordan et al. (2024), Fig. 1C · CC BY 4.0")
I_JORDAN_MEA = img("assets/img/jordan2024_fig1D_organoide_mea.png", "Organoide colocado sobre los electrodos de un MEA de "
                   "la Neuroplatform.", "Jordan et al. (2024), Fig. 1D · CC BY 4.0")
I_JORDAN_CHIP = img("assets/img/jordan2024_fig1E_mea.png", "Un MEA de la Neuroplatform: cuatro sitios con 8 electrodos "
                    "cada uno, uno por organoide, dentro de un canal de perfusión (barra: 1 mm).",
                    "Jordan et al. (2024), Fig. 1E · CC BY 4.0")
I_WM_CORTE = img(_wm("Human Brain Organoid.jpg"), "Corte de un organoide cerebral humano teñido: núcleos (DAPI) y un "
                 "marcador neuronal (VIPR2).", "Nreis1, Wikimedia Commons · CC BY 4.0", COMMONS + "File:Human_Brain_Organoid.jpg")
I_WM_DESARROLLO = img(_wm("Organoid during development (48062903426).jpg"), "Organoide cerebral humano en desarrollo.", "NIH Image Gallery · dominio público",
                      COMMONS + "File:Organoid_during_development_(48062903426).jpg")
I_WM_MATRAZ = img(_wm("Human Cerebral Organoids (53728295930).jpg"), "Organoides cerebrales humanos en medio de cultivo.", "NIAID, Wikimedia Commons · CC BY 2.0",
                  COMMONS + "File:Human_Cerebral_Organoids_(53728295930).jpg")
I_WM_MICROFLUIDICA = img(_wm("3D microfluidic devices to support scalability and long-term homeostasis of brain organoids.jpg"),
                         "Dispositivos microfluídicos para mantener organoides: perfusión de oxígeno y nutrientes y retiro "
                         "de desechos.", "Smirnova et al. (2023), Frontiers in Science · CC BY 4.0",
                         COMMONS + "File:3D_microfluidic_devices_to_support_scalability_and_long-term_homeostasis_of_brain_organoids.jpg")
I_WM_3D = img(_wm("Advances in 3D cell culturing provide the foundation for systems to explore organoid intelligence.jpg"),
              "Cultivo 3D: mayor densidad celular y sináptica y organización más cercana al tejido.",
              "Smirnova et al. (2023), Frontiers in Science · CC BY 4.0",
              COMMONS + "File:Advances_in_3D_cell_culturing_provide_the_foundation_for_systems_to_explore_organoid_intelligence.jpg")
I_WM_ETICA = img(_wm("Preliminary framework of ethical considerations in organoid intelligence research.jpg"),
                 "Marco preliminar de consideraciones éticas para la investigación con organoides.",
                 "Smirnova et al. (2023), Frontiers in Science · CC BY 4.0",
                 COMMONS + "File:Preliminary_framework_of_ethical_considerations_in_organoid_intelligence_research.jpg")
I_WM_FLUJO = img("https://upload.wikimedia.org/wikipedia/commons/d/db/Cerebral_organoid_flowchart.png",
                 "Pasos para obtener un organoide cerebral: de células madre a cuerpo embrioide, inducción neural y "
                 "crecimiento en 3D.", "keval_tilva, Wikimedia Commons · CC BY-SA 3.0",
                 COMMONS + "File:Cerebral_organoid_flowchart.png")

# ---------------------------------------------------------------- expedientes
# Orden = orden de lectura del cartel (las flechas ← → recorren en este orden).
EXPEDIENTES = [
    # ======================================================== columna 1
    {"id": "pregunta", "codigo": "MÉTODO · PREGUNTA", "titulo": "Pregunta de investigación",
     "sub": "Deriva de datos y recuperación sin reentrenamiento",
     "bloques": [
         texto("Deriva", "Cambio en la distribución de los datos de entrada tras el entrenamiento; la exactitud de un "
               "clasificador fijo cae. La respuesta habitual es <b>reentrenar</b>. Aquí se evalúa si una red viva en "
               "circuito cerrado <b>se recupera con la lectura congelada</b>."),
         texto("Motivación", "La inestabilidad de los registros crónicos: el tejido vivo cambia sus conexiones y su "
               "respuesta de forma continua. No se plantea ventaja de rendimiento, eficiencia ni latencia frente al "
               "silicio; ningún trabajo la ha reportado y este diseño no la mide."),
         anim("deriva", "Recuperación esperada por brazo", ""),
         ficha("Términos operativos", [
             ("Organoide", "tejido neuronal humano 3D derivado de hiPSC."),
             ("Circuito cerrado", "retroalimentación condicionada al acierto."),
             ("Exactitud predefinida", "≥ 90 % de la mediana previa a la deriva, sostenida 10 ventanas."),
             ("Deriva", "cambio de distribución definido a priori en datos sintéticos."),
             ("Lectura congelada", "pesos del clasificador fijos, con fecha y hash."),
             ("Control", "mismo cultivo sin retroalimentación (B)."),
             ("Comparador", "red artificial reentrenada (E), margen fijado a priori."),
         ]),
         aviso("<b>Falsabilidad:</b> umbrales y comparadores fijados antes del primer organoide. Si A no alcanza el umbral, "
               "la respuesta es «no» para estas condiciones."),
     ]},

    {"id": "conceptos", "codigo": "REVISIÓN DE LA LITERATURA", "titulo": "Actividad, plasticidad, adaptación y aprendizaje",
     "sub": "Definiciones operativas",
     "bloques": [
         anim("raster", "Ráster de espigas", ""),
         ficha("Definiciones", [
             ("Actividad", "espigas transitorias registradas; no implica procesamiento de información."),
             ("Plasticidad", "cambio de pesos sinápticos o respuestas; pulso de prueba al inicio y al final."),
             ("Adaptación", "reorganización sostenida tras un cambio; variable evaluada."),
             ("Aprendizaje", "término conductual; <b>no se usa ni se evalúa</b>."),
         ]),
         ficha("Cadena causal y nivel de evidencia", [
             ("1 · Actividad", "evidencia sólida."),
             ("2 · Plasticidad", "evidencia parcial: aumentó en DishBrain (Kagan et al., 2022); bloquearla frenó la "
                                 "mejora en Brainoware (Cai et al., 2023)."),
             ("3 · Adaptación", "sin evidencia a largo plazo; objeto del experimento."),
         ]),
         ficha("Antecedentes del circuito cerrado", [
             ("2008", "Chao, Bakkum y Potter: redes corticales en circuito cerrado con una tarea dirigida."),
             ("2018", "Buckley y Toyoizumi: la retroalimentación negativa del entorno estabiliza la actividad y suprime "
                      "fluctuaciones intrínsecas."),
             ("2022", "Kagan et al.: DishBrain, neuronas en un entorno simulado (Pong)."),
             ("2023", "Cai et al.: Brainoware, reservorio con organoide; voz y mapa de Hénon."),
             ("2024", "Jordan et al.: Neuroplatform, organoides operados hasta ≈ 100 días."),
         ]),
         video("8B7Tl6mMeGQ", "Visualizing Neuronal Activity via Calcium Signaling", "LabXchange · Harvard", "4:23"),
     ]},

    {"id": "neuronas", "codigo": "FIGURA 1A", "titulo": "Neuronas sobre electrodos",
     "sub": "DishBrain · Cortical Labs, Monash y UCL · Kagan et al., 2022",
     "bloques": [
         fotos("Microscopía electrónica", [I_KAGAN_SEM, I_KAGAN_SEM2]),
         ficha("Ficha", [
             ("Equipo", "Brett J. Kagan et al., Cortical Labs, Monash University y Karl Friston (UCL)."),
             ("Publicación", "<i>Neuron</i>, 2022: «In vitro neurons learn and exhibit sentience when embodied in a "
                             "simulated game-world»."),
             ("Material", "neuronas corticales humanas (hiPSC) o de ratón, 2D."),
             ("Interfaz", "HD-MEA MaxOne; estimulación y registro en los mismos electrodos."),
             ("Tarea", "Pong simulado: entrada sensorial (pelota) y salida motora (paleta)."),
         ]),
         texto("Relevancia", "Antecedente directo de <b>adaptación en circuito cerrado</b>: mejor desempeño con "
               "retroalimentación que en los controles. De aquí se toman el esquema de retroalimentación y la "
               "codificación por tasa."),
         video("GJaXiR_uvVI", "Neurons in a Dish Learn to Play Pong", "IEEE Spectrum", "1:06"),
         aviso("«Sentiencia» es un término discutido (Milford, Shaw y Starke, 2023); se usa solo el resultado medible. "
               "Latencia y energía: no reportadas."),
     ]},

    {"id": "organoide", "codigo": "FIGURA 1B", "titulo": "Organoide cerebral",
     "sub": "Tejido neuronal humano 3D · ≈ 0,5 mm",
     "bloques": [
         anim("organoide3d", "Modelo 3D", "", ilustracion=True),
         texto("Definición", "Agregado tridimensional <i>in vitro</i> derivado de <b>hiPSC</b>, de ≈ 300–500 µm, que se "
               "autoorganiza en un tejido semejante a una región del cerebro en desarrollo. Contiene neuronas y glía, "
               "presenta actividad eléctrica espontánea y puede alcanzar hasta ≈ 40 % de axones mielinizados (Smirnova et "
               "al., 2023). Sin vascularización, entradas sensoriales ni arquitectura de órgano."),
         aviso("<b>Límite físico:</b> sin vasos, la difusión de oxígeno mantiene sano solo unos cientos de micrómetros; "
               "por encima, el núcleo se necrosa. Por eso el diseño se limita a organoides de ≈ 500 µm con perfusión."),
         fotos("Imágenes", [I_JORDAN_SEM, I_WM_DESARROLLO, I_WM_CORTE, I_WM_MATRAZ]),
         ficha("Obtención", [
             ("1 · Reprogramación", "células somáticas a hiPSC, con consentimiento documentado."),
             ("2 · Inducción neural", "diferenciación dirigida a tejido nervioso."),
             ("3 · Crecimiento 3D", "agregación y maduración en agitación o perfusión."),
             ("4 · En este estudio", "organoides de prosencéfalo, semanas 10–14 (Jordan et al., 2024)."),
         ]),
         fotos("Protocolo de obtención", [I_WM_FLUJO]),
         video("lwReDWWMU0E", "Making Brain Organoids: A Primer", "University of California Television (UCTV)", "2:29"),
         video("A6ugi8K2a7c", "Brain organoid development", "Weizmann Institute of Science", "0:18"),
         texto("3D frente a 2D", "Mayor densidad celular y sináptica y organización más cercana al tejido (Smirnova et al., "
               "2023); el núcleo recibe menos oxígeno, de ahí la perfusión."),
         fotos("", [I_WM_3D]),
     ]},

    {"id": "organoide-mea", "codigo": "FIGURA 1C", "titulo": "Organoide sobre MEA",
     "sub": "Neuroplatform · FinalSpark · Jordan et al., 2024",
     "bloques": [
         anim("organoide-mea", "Organoide sobre la matriz de electrodos", "", ilustracion=True),
         fotos("Figuras del artículo", [I_JORDAN_MEA, I_JORDAN_CHIP]),
         texto("Neuroplatform", "Cuatro sitios de 8 electrodos por MEA, un organoide por sitio, en un canal de perfusión."),
         texto("Propuesta", "<b>HD-MEA CMOS tipo MaxOne</b>: miles de electrodos; estimulación y registro en la misma "
               "superficie."),
         video("6sY5GtUrFzc", "MaxOne Organoid Holder | Stable Brain Organoid Recordings on HD-MEA", "MaxWell Biosystems",
               "0:55"),
         video("mGV5cyWke2I", "MaxOne Organoid Placement Tool", "MaxWell Biosystems", "0:30"),
     ]},

    {"id": "metodo", "codigo": "MÉTODO", "titulo": "Metodología",
     "sub": "Cuatro componentes",
     "bloques": [
         fotos("Antecedente: DishBrain", [I_KAGAN_F1]),
         ficha("Componentes", [
             ("Tejido vivo", "organoides de prosencéfalo (hiPSC), perfusión y control ambiental."),
             ("Interfaz HD-MEA", "CMOS tipo MaxOne; estimulación y registro."),
             ("Codificación", "valor → tasa de pulsos; tasas por electrodo → clase."),
             ("Circuito cerrado", "lectura congelada y retroalimentación según acierto."),
         ]),
         texto("Diferencias con DishBrain", "Organoide 3D en lugar de cultivo 2D; datos con deriva en lugar de Pong; "
               "<b>lectura congelada</b>; dos supervisiones humanas separadas."),
         anim("bucle", "Bucle cerrado", "", ilustracion=False),
     ]},

    {"id": "tejido", "codigo": "TABLA 2 · MATERIAL", "titulo": "Tejido vivo",
     "sub": "Mantenimiento del cultivo",
     "bloques": [
         texto("Condiciones", "37 °C, CO₂ y pH estables, aporte de oxígeno y nutrientes y retiro de desechos mediante "
               "<b>biocámara</b> y <b>perfusión</b>. Viabilidad sobre MEA: hasta ≈ 100 días (Jordan et al., 2024)."),
         fotos("Cultivo y microfluídica", [I_WM_MATRAZ, I_WM_MICROFLUIDICA]),
         video("AgiVmMxClDc", "MaxOne Brain Organoid Plating Protocol", "MaxWell Biosystems", "2:15"),
         aviso("<b>Protocolo:</b> la supervisión de seguridad (no ciega) vigila perfusión, temperatura, pH y CO₂ y puede "
               "pausar; no ve el brazo ni el desempeño."),
     ]},

    {"id": "hdmea", "codigo": "TABLA 2 · INTERFAZ", "titulo": "Interfaz HD-MEA",
     "sub": "Matriz de microelectrodos CMOS de alta densidad",
     "bloques": [
         anim("mea", "Mapa de actividad", "", ilustracion=True),
         ficha("Especificaciones (tipo MaxOne)", [
             ("Tecnología", "CMOS: electrónica integrada bajo los electrodos; resolución subcelular."),
             ("Electrodos", "26 400 en ≈ 3,9 × 2,1 mm, paso de 17,5 µm (MaxWell Biosystems)."),
             ("Canales", "hasta 1 024 simultáneos, seleccionables."),
             ("Función", "estimulación y registro."),
             ("En este estudio", "8 electrodos de entrada y 8 de salida, fijados antes de la primera sesión."),
         ]),
         fotos("Cultivo sobre el chip", [I_KAGAN_SEM2]),
         video("geCaERWqIMY", "High-resolution Axonal Action Potential Propagation Tracking", "MaxWell Biosystems", "0:16"),
         video("GR7XzMkBuQM", "What Is Microelectrode Array (MEA) Technology?", "Axion BioSystems", "3:41"),
     ]},

    {"id": "codificacion", "codigo": "TABLA 2 · CODIFICACIÓN", "titulo": "Codificación por tasa",
     "sub": "4–40 Hz · 75 mV (Kagan et al., 2022)",
     "bloques": [
         anim("tasa", "Valor → frecuencia de pulsos", "", ilustracion=True),
         texto("Entrada", "8 canales de datos → 8 electrodos de entrada; la magnitud del valor fija la frecuencia del tren "
               "de pulsos (<i>rate coding</i>)."),
         texto("Salida", "Espigas por ventana de 1 s en 8 electrodos de salida → vector de tasas → regresión logística "
               "<b>congelada</b> → clase."),
     ]},

    {"id": "bucle", "codigo": "FIGURA 2", "titulo": "Bucle cerrado",
     "sub": "Predecible si acierta, aleatorio si falla",
     "bloques": [
         anim("bucle", "Secuencia", "", ilustracion=False),
         ficha("Retroalimentación (Kagan et al., 2022)", [
             ("Acierto", "estímulo predecible: 100 Hz, 100 ms."),
             ("Error", "estímulo aleatorio: 5 Hz, 150 mV, sitios al azar."),
             ("Marco", "reducción de lo impredecible; interpretativo, no mecanismo demostrado."),
         ]),
         video("DyqEvhUH5s8", "Neurocomputing with Brain Organoids: Closed-Loop Learning and Network Dynamics",
               "MaxWell Biosystems (seminario)", "1:07:28"),
     ]},

    # ======================================================== columna 2
    {"id": "hipotesis", "codigo": "MÉTODO · HIPÓTESIS", "titulo": "Hipótesis y análisis",
     "sub": "Tiempo hasta la recuperación · Kaplan–Meier",
     "bloques": [
         anim("kaplan", "Curvas de Kaplan–Meier", ""),
         aviso("<b>Diseño sin resultados:</b> ningún organoide ha clasificado datos; las curvas son ilustrativas."),
         ficha("Hipótesis", [
             ("H1 · exploratoria", "A se recupera en menos ventanas que B."),
             ("H2 · no inferioridad", "A no es peor que E por más de HR = 1,5; <b>E decide la relevancia práctica</b>."),
             ("H1 sí, H2 no", "adaptación sin relevancia práctica."),
         ]),
         ficha("Por qué Cox", [
             ("Evento", "tiempo hasta la recuperación, en ventanas."),
             ("Censura", "si un organoide muere o terminan las sesiones antes del evento, se sabe que no se recuperó hasta "
                         "ese punto, pero no cuándo lo habría hecho; Cox usa esa información y un ANOVA no."),
             ("Fragilidad", "efecto aleatorio por lote y organoide: absorbe la variabilidad biológica entre cultivos."),
         ]),
         aviso("<b>Potencia:</b> ≈ 16 eventos; efecto mínimo detectable HR ≈ 4. Un positivo exige réplica; un nulo no "
               "refuta."),
     ]},

    {"id": "brazos", "codigo": "TABLA 1", "titulo": "Brazos experimentales",
     "sub": "Cada control descarta una explicación alternativa",
     "bloques": [
         anim("brazos", "Estímulo y retroalimentación por brazo", "", ilustracion=True),
         ficha("Brazos", [
             ("A", "circuito cerrado con retroalimentación."),
             ("B", "mismo estímulo, sin retroalimentación."),
             ("C", "sin estímulo: deriva del equipo o del cultivo."),
             ("D", "red artificial congelada: magnitud de la deriva."),
             ("E", "red artificial reentrenada en línea: <b>comparador principal</b>; define si el resultado tiene "
                   "relevancia práctica."),
         ]),
         aviso("Asignación aleatoria de brazos dentro de cada lote; ningún brazo tiene resultados."),
     ]},

    {"id": "recuperacion", "codigo": "MÉTODO · RECUPERACIÓN", "titulo": "Criterio de recuperación",
     "sub": "Fijado antes de medir",
     "bloques": [
         anim("deriva", "Umbral y ventana deslizante", ""),
         ficha("Regla", [
             ("Métrica", "exactitud balanceada, ventana deslizante de 20 × 1 s."),
             ("Umbral", "≥ 90 % de la mediana previa a la deriva, mismo organoide."),
             ("Persistencia", "10 ventanas."),
             ("Recaída", "recuperación transitoria; no cuenta."),
             ("Censura", "fin de las 5 sesiones, muerte del cultivo o fallo del equipo."),
         ]),
     ]},

    {"id": "supervision", "codigo": "MÉTODO · SUPERVISIÓN", "titulo": "Supervisión humana",
     "sub": "Cuidado del cultivo separado de la decisión científica",
     "bloques": [
         ficha("Roles", [
             ("Seguridad · no ciega", "cuida el cultivo y puede pausar; no ve brazo ni desempeño."),
             ("Científica · ciega", "aplica los criterios sobre datos anonimizados; no toca el cultivo."),
             ("Bitácora", "solo de adición, publicada con los datos."),
             ("Sensibilidad", "reanálisis con las corridas excluidas; si cambia la conclusión, no concluyente."),
         ]),
         texto("Justificación", "Descartar sesiones, pausar o excluir ventanas son decisiones humanas; con el análisis "
               "cegado no dependen del brazo que va ganando."),
     ]},

    {"id": "modelo3d", "codigo": "FIGURA 3", "titulo": "Modelo 3D de la propuesta",
     "sub": "Modelo conceptual, no a escala",
     "bloques": [
         modelo("propuesta", "Capas", ""),
         ficha("Capas", [
             ("1 · Sustrato CMOS y microfluídica", "electrónica del chip y canales de perfusión."),
             ("2 · HD-MEA", "estimulación y registro."),
             ("3 · Organoide", "tejido bajo prueba."),
             ("4 · Biocámara", "perfusión, temperatura, CO₂ y pH."),
             ("5 · Software y supervisión", "codificación, lectura congelada y supervisión humana."),
         ]),
         anim("organoide-mea", "Capas 2 y 3", "", ilustracion=True),
     ]},

    {"id": "espigas", "codigo": "TABLA 2 · ESPIGAS", "titulo": "Detección de espigas",
     "sub": "Umbral T = 6 × mediana(σ) (Jordan et al., 2024)",
     "bloques": [
         anim("espigas", "Detección por umbral", "", ilustracion=True),
         texto("Sin <i>spike sorting</i>", "Se cuentan espigas por electrodo, sin asignarlas a neuronas: una decisión "
               "humana menos."),
         video("geCaERWqIMY", "High-resolution Axonal Action Potential Propagation Tracking", "MaxWell Biosystems", "0:16"),
     ]},

    {"id": "lectura", "codigo": "TABLA 2 · LECTURA", "titulo": "Lectura congelada",
     "sub": "Regresión logística entrenada antes de la deriva",
     "bloques": [
         anim("lectura", "Tasas → clase", "", ilustracion=True),
         ficha("Reglas", [
             ("Entrenamiento", "ventanas previas a la deriva del mismo organoide; validación cruzada por bloques."),
             ("Congelación", "pesos publicados con fecha y hash antes de la primera ventana con deriva."),
             ("Reentrenamiento", "invalida la corrida."),
         ]),
         texto("Implicación", "Con los pesos fijos, una recuperación de la exactitud solo puede deberse a un cambio "
               "<b>en el tejido</b>."),
     ]},

    {"id": "datos", "codigo": "TABLA 2 · DATOS", "titulo": "Datos sintéticos con deriva",
     "sub": "8 canales · 2 clases · ventanas de 1 s",
     "bloques": [
         anim("datos", "Series por canal", ""),
         texto("Datos sintéticos", "Inicio y magnitud de la deriva conocidos. Limitación: no se extrapola a datos reales ni "
               "a más clases."),
     ]},

    # ======================================================== columna 3
    {"id": "dishbrain", "codigo": "TABLA 3 · DISHBRAIN", "titulo": "DishBrain",
     "sub": "Kagan et al., 2022 · Neuron",
     "bloques": [
         anim("pong", "Paradigma", "", ilustracion=True),
         video("9ksLuRoEq6A", "Human brain cells in a dish learn to play Pong", "New Scientist", "1:00"),
         modelo("dishbrain", "Esquema 3D", ""),
         ficha("Resultados", [
             ("Material", "cultivo 2D de neuronas humanas (hiPSC) o de ratón sobre HD-MEA MaxOne."),
             ("Paradigma", "circuito cerrado con Pong simulado."),
             ("Resultado", "mejor desempeño con bucle cerrado que en los controles."),
             ("Plasticidad", "aumentó durante el juego."),
             ("Latencia y energía", "<span class='pill nr'>No reportadas</span>"),
         ]),
         fotos("Figuras del artículo", [I_KAGAN_F1, I_KAGAN_SEM]),
     ]},

    {"id": "brainoware", "codigo": "TABLA 3 · BRAINOWARE", "titulo": "Brainoware",
     "sub": "Cai et al., 2023 · Nature Electronics · Indiana University y Cincinnati Children's",
     "bloques": [
         anim("reservorio", "Cómputo de reservorio", "", ilustracion=True),
         ficha("Resultados", [
             ("Material", "organoide cerebral humano 3D sobre HD-MEA."),
             ("Paradigma", "reservorio; solo se entrena la lectura."),
             ("Tareas", "reconocimiento de voz (vocales, 8 hablantes) y predicción del mapa de Hénon."),
             ("Plasticidad", "al bloquearla, la mejora se frenó."),
             ("Latencia y energía", "<span class='pill nr'>No reportadas</span>"),
         ]),
         modelo("brainoware", "Esquema 3D", ""),
         texto("Diferencia con la propuesta", "Brainoware <b>entrena la lectura</b>; aquí se congela."),
         video("txtDpCLHUkU", "Here's How Biocomputing Works And Matters For AI", "Bloomberg Originals", "24:02"),
     ]},

    {"id": "neuroplatform", "codigo": "REFERENCIAS · NEUROPLATFORM", "titulo": "Neuroplatform (FinalSpark)",
     "sub": "Infraestructura · Jordan et al., 2024",
     "bloques": [
         video("5wILRLhAq1g", "FinalSpark Neuroplatform used to control remotely the flight of a virtual butterfly",
               "FinalSpark", "1:21"),
         ficha("Características", [
             ("Organoides", "16, en 4 MEA de 4 sitios × 8 electrodos."),
             ("Viabilidad", "hasta ≈ 100 días sobre el MEA."),
             ("Mantenimiento", "incubadora y perfusión microfluídica."),
             ("Acceso", "remoto, para grupos de investigación."),
         ]),
         fotos("Figuras del artículo", [I_JORDAN_CHIP, I_JORDAN_MEA, I_JORDAN_SEM]),
         modelo("neuroplatform", "Esquema 3D", ""),
         fotos("Microfluídica", [I_WM_MICROFLUIDICA]),
         video("7nRM247t4jM", "Can living neurons become a new computing substrate?", "FinalSpark", "1:12:59"),
         aviso("Demuestra operación sostenida de organoides en chip, no ventaja de cómputo."),
     ]},

    {"id": "nr", "codigo": "TABLA 3 · NO REPORTADO", "titulo": "Latencia y energía",
     "sub": "Sin ventaja frente al silicio",
     "bloques": [
         texto("Ausente en la literatura", "Ni DishBrain ni Brainoware reportan latencia ni consumo del sistema completo "
               "(incubadora, perfusión, chip y cómputo)."),
         texto("Implicación", "La eficiencia del tejido aislado no equivale a la del sistema. Energía y latencia quedan "
               "<b>fuera del estudio</b> y son la primera línea futura."),
     ]},

    {"id": "limites", "codigo": "CONCLUSIONES · LÍMITES", "titulo": "Límites",
     "sub": "Declarados antes de medir",
     "bloques": [
         ficha("Límites", [
             ("Energía y latencia", "fuera del estudio."),
             ("Potencia", "no confirmatoria; un positivo exige réplica."),
             ("Tarea", "sintética y binaria."),
             ("Mecanismo", "plasticidad medida de forma indirecta."),
         ]),
         ficha("Objeciones previsibles", [
             ("Escalamiento", "sin vascularización, la difusión de oxígeno limita el tejido sano a unos cientos de µm; "
                              "por eso el diseño usa organoides de ≈ 500 µm."),
             ("Variabilidad entre organoides", "es posible obtener diversidad celular reproducible (Velasco et al., 2019), "
                                               "pero el estrés celular del cultivo altera la especificación (Bhaduri et "
                                               "al., 2020). Respuesta del diseño: aleatorización dentro del lote y "
                                               "fragilidad por lote en el modelo de Cox."),
             ("Arquitectura 3D", "su control preciso no está resuelto en la literatura actual."),
         ]),
         texto("Niveles de conclusión", "1) <b>Viabilidad</b> del protocolo y estabilidad de la lectura. 2) <b>Señal "
               "preliminar</b> direccional entre A y B. 3) <b>Confirmación</b>, con réplica. Este estudio aspira al "
               "primero y, con reservas, al segundo."),
     ]},

    {"id": "futuro", "codigo": "CONCLUSIONES · TRABAJO FUTURO", "titulo": "Trabajo futuro",
     "sub": "Energía y latencia · réplica con potencia · tarea no sintética",
     "bloques": [
         video("3KeC8gxopio", "This computer runs on living human brain cells", "Reuters", "2:34"),
         video("yRV8fSw6HaE", "Living Human Brain Cells Play DOOM on a CL1", "Cortical Labs", "6:29"),
         texto("Ética", "Procedencia y consentimiento documentados, aprobación de comité y datos abiertos (Boyd et al., "
               "2026; Milford, Shaw y Starke, 2023)."),
         fotos("", [I_WM_ETICA]),
         video("3dIjWDCchtc", "The future of organoid intelligence", "Frontiers Forum · Thomas Hartung et al.",
               "1:24:52"),
     ]},
]

# Zonas del cartel que abren cada expediente (además de los atributos puestos en plantilla.py).
CREDITO_EXPEDIENTES = ("Expedientes interactivos: figuras de Kagan et al. (2022) y Jordan et al. (2024), CC BY 4.0; fotos "
                       "de Wikimedia Commons con la licencia indicada en cada pie; videos incrustados desde YouTube, de sus "
                       "canales originales. Animaciones: elaboración propia (las marcadas «ilustración» no son datos).")
