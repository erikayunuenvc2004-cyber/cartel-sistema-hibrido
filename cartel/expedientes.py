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
I_WM_DESARROLLO = img(_wm("Organoid during development (48062903426).jpg"), "Organoide cerebral humano en desarrollo. Del "
                      "tamaño de una semilla de amapola a un chícharo.", "NIH Image Gallery · dominio público",
                      COMMONS + "File:Organoid_during_development_(48062903426).jpg")
I_WM_MATRAZ = img(_wm("Human Cerebral Organoids (53728295930).jpg"), "Matraz con organoides cerebrales humanos en medio de "
                  "cultivo: los puntos blancos son los organoides.", "NIAID, Wikimedia Commons · CC BY 2.0",
                  COMMONS + "File:Human_Cerebral_Organoids_(53728295930).jpg")
I_WM_MICROFLUIDICA = img(_wm("3D microfluidic devices to support scalability and long-term homeostasis of brain organoids.jpg"),
                         "Dispositivos microfluídicos para mantener organoides: perfusión de oxígeno y nutrientes y retiro "
                         "de desechos.", "Smirnova et al. (2023), Frontiers in Science · CC BY 4.0",
                         COMMONS + "File:3D_microfluidic_devices_to_support_scalability_and_long-term_homeostasis_of_brain_organoids.jpg")
I_WM_3D = img(_wm("Advances in 3D cell culturing provide the foundation for systems to explore organoid intelligence.jpg"),
              "Por qué 3D: mayor densidad celular, más sinapsis y organización más parecida al tejido que un cultivo plano.",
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
    {"id": "pregunta", "codigo": "01 · PREGUNTA", "titulo": "La pregunta, palabra por palabra",
     "sub": "Qué es la deriva y qué tendría que pasar para responder «sí»",
     "bloques": [
         texto("Deriva, en una frase", "Un clasificador aprende con datos de cierto tipo. Si después los datos cambian "
               "(otro sensor, otra estación del año, otro paciente), su exactitud cae aunque nadie lo haya tocado. A eso se "
               "le llama <b>deriva</b>. La solución habitual es <b>reentrenar</b>. Aquí se pregunta si una red viva puede "
               "<b>recuperarse sola</b>, con la lectura congelada."),
         anim("deriva", "Cómo se vería una recuperación", "Pulsa «Aplicar deriva»: la exactitud cae. La curva del brazo A "
              "muestra el caso que respondería «sí»; la D (red congelada), el que no se recupera; la E (red reentrenada), "
              "la referencia práctica."),
         ficha("Cada pieza de la pregunta", [
             ("Organoide", "tejido neuronal humano en 3D, derivado de células madre (hiPSC)."),
             ("Circuito cerrado", "la red recibe retroalimentación según acierte o falle."),
             ("Exactitud predefinida", "≥ 90 % de su propia mediana antes de la deriva, sostenida 10 ventanas."),
             ("Deriva concreta", "un cambio de distribución definido de antemano en datos sintéticos."),
             ("Sin reentrenar la lectura", "los pesos del clasificador se congelan con fecha y hash."),
             ("Antes que sus controles", "frente al mismo cultivo sin retroalimentación (B)."),
             ("No peor que una red reentrenada", "comparador principal (E), con margen fijado antes de medir."),
         ]),
         aviso("<b>Por qué es falsable:</b> cada término tiene un umbral y un comparador fijados antes del primer organoide. "
               "Si el brazo A no alcanza el umbral, la respuesta es «no» para estas condiciones."),
     ]},

    {"id": "conceptos", "codigo": "02 · CONCEPTOS", "titulo": "Cuatro palabras que no son sinónimos",
     "sub": "Actividad, plasticidad, adaptación y aprendizaje",
     "bloques": [
         anim("raster", "Actividad: así se ven los disparos", "Cada fila es un electrodo; cada raya, una espiga detectada. "
              "Las columnas densas son ráfagas de red, típicas de cultivos y organoides.", ilustracion=True),
         ficha("Definiciones operativas del cartel", [
             ("Actividad", "disparos registrados. Que una red dispare no significa que procese información."),
             ("Plasticidad", "cambio en conexiones o respuestas. Se mediría con un pulso de prueba al inicio y al final."),
             ("Adaptación", "mejora tras un cambio. Es lo que se pone a prueba."),
             ("Aprendizaje", "mejora que persiste sin retroalimentación. <b>Este estudio no lo evalúa.</b>"),
         ]),
         texto("La cadena causal supuesta", "<b>Plasticidad → cambio de la dinámica → recuperación de la exactitud.</b> "
               "Solo el primer eslabón tiene evidencia y es indirecta: en Brainoware, bloquear la plasticidad frenó la "
               "mejora (Cai et al., 2023). Los eslabones 2 y 3 son justo lo que el experimento pondría a prueba."),
         video("8B7Tl6mMeGQ", "Visualizing Neuronal Activity via Calcium Signaling", "LabXchange · Harvard", "4:23",
               "Otra forma de ver la actividad: por imagen de calcio en lugar de electrodos."),
     ]},

    {"id": "neuronas", "codigo": "02 · FIGURA 1A", "titulo": "Neuronas sobre electrodos",
     "sub": "DishBrain · Cortical Labs (Melbourne) con Monash y UCL · Kagan et al., 2022",
     "bloques": [
         fotos("La imagen, sin tramar", [I_KAGAN_SEM, I_KAGAN_SEM2]),
         ficha("Quién y qué", [
             ("Equipo", "Brett J. Kagan y colegas, Cortical Labs, con Monash University y Karl Friston (UCL)."),
             ("Publicación", "<i>Neuron</i>, 2022: «In vitro neurons learn and exhibit sentience when embodied in a "
                             "simulated game-world»."),
             ("Material", "neuronas corticales humanas (de hiPSC) o de ratón, cultivadas en 2D."),
             ("Interfaz", "chip HD-MEA MaxOne: los mismos electrodos estimulan y registran."),
             ("Tarea", "jugar Pong simulado: el estímulo dice dónde está la pelota y la actividad mueve la paleta."),
         ]),
         texto("Por qué aparece en este cartel", "Es el antecedente más cercano de <b>adaptación en circuito cerrado</b>: "
               "con retroalimentación, el desempeño mejoró frente a los controles sin ella. El protocolo de este cartel "
               "toma de aquí el esquema de retroalimentación (predecible si acierta, aleatoria si falla) y los parámetros "
               "de codificación por tasa."),
         video("GJaXiR_uvVI", "Neurons in a Dish Learn to Play Pong", "IEEE Spectrum", "1:06"),
         aviso("El título del artículo habla de «sentiencia»; ese término es discutido (Milford, Shaw y Starke, 2023). "
               "El cartel solo usa el resultado medible: mejora con bucle cerrado. Latencia y energía: no reportadas."),
     ]},

    {"id": "organoide", "codigo": "02 · FIGURA 1B", "titulo": "¿Qué es un organoide cerebral?",
     "sub": "Tejido neuronal humano en 3D, del tamaño de una semilla",
     "bloques": [
         anim("organoide3d", "Modelo 3D animado del organoide", "Arrastra para girar, rueda para acercar, doble clic para "
              "restablecer. Los destellos son disparos; cuando muchos coinciden, es una ráfaga de red.", ilustracion=True),
         texto("Qué es", "Un <b>organoide</b> es un agregado de células derivadas de <b>células madre pluripotentes "
               "inducidas (hiPSC)</b> que, al crecer en 3D, se organizan solas en un tejido parecido a una región del "
               "cerebro en desarrollo. Mide ≈ 0,5 mm, tiene neuronas y glía, y produce actividad eléctrica espontánea. "
               "<b>No es un cerebro:</b> no tiene vasos sanguíneos, ni entradas sensoriales, ni la arquitectura de un "
               "órgano completo."),
         fotos("Fotos reales", [I_JORDAN_SEM, I_WM_DESARROLLO, I_WM_CORTE, I_WM_MATRAZ]),
         ficha("Cómo se obtiene", [
             ("1 · Células madre", "células de piel o sangre reprogramadas a hiPSC (con consentimiento documentado)."),
             ("2 · Inducción neural", "señales químicas las dirigen hacia tejido nervioso."),
             ("3 · Crecimiento 3D", "se agregan en esferas y maduran semanas en agitación o perfusión."),
             ("4 · En este estudio", "organoides de prosencéfalo, semanas 10–14 (Jordan et al., 2024)."),
         ]),
         fotos("El proceso, en un diagrama", [I_WM_FLUJO]),
         video("lwReDWWMU0E", "Making Brain Organoids: A Primer", "University of California Television (UCTV)", "2:29"),
         video("A6ugi8K2a7c", "Brain organoid development", "Weizmann Institute of Science", "0:18",
               "Desarrollo de un organoide en el tiempo."),
         texto("Por qué 3D y no un cultivo plano", "Más densidad celular, más sinapsis y una organización más parecida al "
               "tejido (Smirnova et al., 2023). A cambio, el centro recibe menos oxígeno: por eso se necesita perfusión."),
         fotos("", [I_WM_3D]),
     ]},

    {"id": "organoide-mea", "codigo": "02 · FIGURA 1C", "titulo": "Organoide sobre MEA",
     "sub": "Neuroplatform · FinalSpark (Suiza) · Jordan et al., 2024",
     "bloques": [
         anim("organoide-mea", "El organoide sentado en los electrodos", "Cada electrodo que se ilumina registró una espiga "
              "cerca de él. Así se convierte la actividad del tejido en números.", ilustracion=True),
         fotos("Imágenes del artículo", [I_JORDAN_MEA, I_JORDAN_CHIP]),
         texto("Qué se ve", "Un organoide apoyado sobre una matriz de microelectrodos (<b>MEA</b>). En la Neuroplatform "
               "cada MEA tiene cuatro sitios de 8 electrodos, uno por organoide, dentro de un canal por el que circula el "
               "medio de cultivo."),
         texto("Diferencia con la propuesta", "La propuesta usa un <b>HD-MEA CMOS tipo MaxOne</b>, con miles de electrodos "
               "y la misma superficie para estimular y registrar. Los videos de abajo muestran ese tipo de chip con "
               "organoides."),
         video("6sY5GtUrFzc", "MaxOne Organoid Holder | Stable Brain Organoid Recordings on HD-MEA", "MaxWell Biosystems",
               "0:55"),
         video("mGV5cyWke2I", "MaxOne Organoid Placement Tool", "MaxWell Biosystems", "0:30"),
     ]},

    {"id": "metodo", "codigo": "03 · MÉTODO", "titulo": "La metodología, de un vistazo",
     "sub": "Cuatro piezas y un bucle",
     "bloques": [
         fotos("Así se veía la metodología en el antecedente directo", [I_KAGAN_F1]),
         ficha("Las cuatro piezas del método", [
             ("Tejido vivo", "organoides de prosencéfalo de hiPSC con perfusión y control ambiental."),
             ("Interfaz HD-MEA", "chip CMOS tipo MaxOne: los mismos electrodos estimulan y registran."),
             ("Codificación", "cada valor se convierte en una tasa de pulsos; las tasas por electrodo, en una clase."),
             ("Circuito cerrado", "lectura congelada y retroalimentación según acierto."),
         ]),
         texto("Qué cambia respecto a DishBrain", "Organoide 3D en lugar de cultivo plano; datos con deriva en lugar de "
               "Pong; <b>lectura congelada</b> (nadie reentrena el clasificador) y dos supervisiones humanas separadas."),
         anim("bucle", "El bucle, paso a paso", "Avanza solo; también puedes pulsar cada paso.", ilustracion=False),
     ]},

    {"id": "tejido", "codigo": "03 · PIEZA 1", "titulo": "Tejido vivo",
     "sub": "Mantener vivo el organoide es la mitad del experimento",
     "bloques": [
         texto("Qué necesita", "37 °C, CO₂ y pH estables, oxígeno y nutrientes constantes y retiro de desechos. En un "
               "chip se logra con una <b>biocámara</b> y <b>perfusión</b> (medio que circula). En la Neuroplatform los "
               "organoides viven hasta unos 100 días sobre el MEA (Jordan et al., 2024)."),
         fotos("Cómo se ve en la realidad", [I_WM_MATRAZ, I_WM_MICROFLUIDICA]),
         video("AgiVmMxClDc", "MaxOne Brain Organoid Plating Protocol", "MaxWell Biosystems", "2:15",
               "Cómo se coloca un organoide sobre el chip."),
         aviso("<b>En el protocolo:</b> la supervisión de seguridad (no ciega) vigila perfusión, temperatura, pH y CO₂ y "
               "puede pausar una corrida, pero no ve el brazo asignado ni el desempeño."),
     ]},

    {"id": "hdmea", "codigo": "03 · PIEZA 2", "titulo": "Interfaz HD-MEA",
     "sub": "Un chip CMOS que escucha y habla con las neuronas",
     "bloques": [
         anim("mea", "Mapa de actividad en el chip", "Vista desde arriba de una rejilla de electrodos: cada punto se enciende "
              "con la actividad cercana. Los pulsos de estímulo salen de los electrodos de entrada (contorno).",
              ilustracion=True),
         ficha("Ficha técnica (tipo MaxOne)", [
             ("Electrodos", "26 400 en ≈ 3,9 × 2,1 mm (ficha de MaxWell Biosystems)."),
             ("Canales", "hasta 1 024 registrados a la vez; se eligen qué electrodos leer."),
             ("Doble función", "los mismos electrodos estimulan y registran."),
             ("En este estudio", "8 electrodos de entrada y 8 de salida, fijados antes de la primera sesión."),
         ]),
         fotos("Neuronas sobre el chip", [I_KAGAN_SEM2]),
         video("geCaERWqIMY", "High-resolution Axonal Action Potential Propagation Tracking", "MaxWell Biosystems", "0:16",
               "Un potencial de acción viajando por un axón, visto con un HD-MEA."),
         video("GR7XzMkBuQM", "What Is Microelectrode Array (MEA) Technology?", "Axion BioSystems", "3:41",
               "Explicación general de cómo funciona un MEA."),
     ]},

    {"id": "codificacion", "codigo": "03 · PIEZA 3", "titulo": "Codificación por tasa",
     "sub": "Convertir números en pulsos, y pulsos en una clase",
     "bloques": [
         anim("tasa", "Prueba la codificación", "Mueve el valor: la frecuencia del tren de pulsos cambia entre 4 y 40 Hz, "
              "como en Kagan et al. (2022). Amplitud: 75 mV.", ilustracion=True),
         texto("Ida", "Cada uno de los 8 canales de datos se asigna a un electrodo de entrada. Un valor alto produce más "
               "pulsos por segundo; uno bajo, menos (<i>rate coding</i>)."),
         texto("Vuelta", "En los 8 electrodos de salida se cuentan las espigas de cada ventana de 1 s. Ese vector de tasas "
               "entra a una regresión logística <b>congelada</b> que decide la clase."),
     ]},

    {"id": "bucle", "codigo": "03 · FIGURA 2", "titulo": "El bucle cerrado en seis pasos",
     "sub": "Predecible si acierta, aleatorio si falla",
     "bloques": [
         anim("bucle", "Recorrido animado", "Avanza solo; pulsa un paso para detenerte en él.", ilustracion=False),
         ficha("Retroalimentación (como en Kagan et al., 2022)", [
             ("Acierto", "estímulo predecible: 100 Hz durante 100 ms."),
             ("Error", "estímulo aleatorio: 5 Hz, 150 mV, en sitios al azar."),
             ("Idea", "una red tiende a reducir lo impredecible; marco interpretativo, no mecanismo demostrado."),
         ]),
         video("DyqEvhUH5s8", "Neurocomputing with Brain Organoids: Closed-Loop Learning and Network Dynamics",
               "MaxWell Biosystems (seminario)", "1:07:28", "Para profundizar: bucle cerrado con organoides."),
     ]},

    # ======================================================== columna 2
    {"id": "hipotesis", "codigo": "04 · HIPÓTESIS", "titulo": "H1, H2 y cómo se leerían",
     "sub": "Tiempo hasta la recuperación, con curvas de supervivencia",
     "bloques": [
         anim("kaplan", "Curvas de Kaplan–Meier (ilustración)", "Cada escalón es un organoide que se recupera; las "
              "marcas «+» son corridas censuradas (no se recuperaron antes de terminar). Una curva que baja antes significa "
              "recuperación más rápida."),
         ficha("Las dos hipótesis", [
             ("H1 · exploratoria", "A (circuito cerrado) se recupera en menos ventanas que B (sin retroalimentación)."),
             ("H2 · no inferioridad", "A no es peor que E (red reentrenada) por más de una razón de riesgo de 1,5."),
             ("Si H1 sí y H2 no", "hay adaptación, pero sin relevancia práctica."),
         ]),
         aviso("<b>Potencia:</b> con ≈ 16 eventos, el efecto mínimo detectable es una razón de riesgo ≈ 4. Un resultado "
               "positivo justificaría una réplica; uno nulo no refutaría la hipótesis."),
     ]},

    {"id": "brazos", "codigo": "04 · BRAZOS", "titulo": "Cinco brazos, cinco preguntas",
     "sub": "Cada control descarta una explicación alternativa",
     "bloques": [
         anim("brazos", "Qué recibe cada brazo", "Los pulsos aqua son estímulo; el destello oscuro, retroalimentación.",
              ilustracion=True),
         ficha("Para qué sirve cada uno", [
             ("A", "circuito cerrado con retroalimentación: la condición de interés."),
             ("B", "mismo estímulo sin retroalimentación: ¿importa la retroalimentación o basta estimular?"),
             ("C", "sin estímulo: ¿cuánto cambia el equipo o el cultivo por sí solo?"),
             ("D", "red artificial congelada: empeora por construcción; muestra el tamaño de la deriva."),
             ("E", "red artificial reentrenada en línea: <b>comparador principal</b>, la solución habitual."),
         ]),
     ]},

    {"id": "recuperacion", "codigo": "04 · RECUPERACIÓN", "titulo": "¿Cuándo cuenta como «recuperado»?",
     "sub": "Un umbral fijado antes de medir",
     "bloques": [
         anim("deriva", "Umbral y ventana deslizante", "La línea punteada es el 90 % de la mediana previa a la deriva del "
              "mismo organoide. Para contar, la curva debe quedarse arriba 10 ventanas seguidas."),
         ficha("Regla", [
             ("Métrica", "exactitud balanceada en ventana deslizante de 20 ventanas de 1 s."),
             ("Umbral", "≥ 90 % de la mediana previa a la deriva, del mismo organoide."),
             ("Persistencia", "sostenida 10 ventanas."),
             ("Recaída", "si vuelve a caer, es recuperación transitoria y no cuenta."),
             ("Censura", "fin de las 5 sesiones, muerte del cultivo o fallo del equipo; la corrida se conserva."),
         ]),
     ]},

    {"id": "supervision", "codigo": "04 · SUPERVISIÓN", "titulo": "Dos supervisiones que no se ven entre sí",
     "sub": "Separar el cuidado del cultivo de la decisión científica",
     "bloques": [
         ficha("Roles", [
             ("Seguridad · no ciega", "cuida el cultivo y puede pausar. No ve el brazo ni el desempeño."),
             ("Científica · ciega", "aplica los criterios sobre datos anonimizados, antes del desenlace. No toca el cultivo."),
             ("Bitácora", "de solo añadir, publicada con los datos."),
             ("Sensibilidad", "se recalcula con las corridas excluidas; si la conclusión cambia, es no concluyente."),
         ]),
         texto("Por qué importa", "En los experimentos con cultivos vivos hay muchas decisiones humanas (descartar una "
               "sesión, pausar, excluir ventanas). Si quien decide sabe qué brazo va ganando, puede sesgar el resultado "
               "sin querer. Separar los roles y cegar el análisis cierra esa puerta."),
     ]},

    {"id": "modelo3d", "codigo": "05 · FIGURA 3", "titulo": "Modelo 3D de la propuesta",
     "sub": "Cinco capas, de abajo hacia arriba · modelo conceptual, no a escala",
     "bloques": [
         modelo("propuesta", "Gíralo, acércalo, sepáralo", "Arrastra para girar · rueda para acercar · doble clic para "
                "restablecer · la barra separa las capas."),
         ficha("Las capas", [
             ("1 · Sustrato CMOS y microfluídica", "la electrónica del chip y los canales por donde circula el medio."),
             ("2 · HD-MEA", "rejilla de electrodos que estimula (sube) y registra (baja)."),
             ("3 · Organoide vivo", "el tejido que se pone a prueba."),
             ("4 · Biocámara", "perfusión, temperatura, CO₂ y pH."),
             ("5 · Software y decisión humana", "codificación, lectura congelada y las dos supervisiones."),
         ]),
         anim("organoide-mea", "Capas 2 y 3 en acción", "El organoide sobre la rejilla; cada electrodo se enciende con la "
              "actividad cercana.", ilustracion=True),
         aviso("Modelo <b>conceptual</b>: muestra la arquitectura propuesta, no un equipo construido."),
     ]},

    {"id": "espigas", "codigo": "05 · ESPIGAS", "titulo": "De voltaje a espigas",
     "sub": "Umbral T = 6 × mediana(σ) (Jordan et al., 2024)",
     "bloques": [
         anim("espigas", "Detección por umbral", "La señal de un electrodo con ruido; cada cruce de la línea punteada cuenta "
              "como espiga. Abajo, la tasa por ventana de 1 s.", ilustracion=True),
         texto("Sin separación de espigas", "No se intenta saber qué neurona disparó (<i>spike sorting</i>): se cuentan "
               "espigas por electrodo. Así se elimina una fuente de decisión humana."),
         video("geCaERWqIMY", "High-resolution Axonal Action Potential Propagation Tracking", "MaxWell Biosystems", "0:16"),
     ]},

    {"id": "lectura", "codigo": "05 · LECTURA", "titulo": "La lectura congelada",
     "sub": "Regresión logística entrenada antes de la deriva y luego intocable",
     "bloques": [
         anim("lectura", "Tasas → clase", "Ocho tasas entran a un clasificador con pesos fijos. Si la red viva "
              "cambia su respuesta, la clase puede volver a ser correcta sin tocar los pesos.", ilustracion=True),
         ficha("Reglas", [
             ("Entrenamiento", "solo con ventanas previas a la deriva del mismo organoide; validación cruzada por bloques."),
             ("Congelación", "los pesos se publican con fecha y hash antes de la primera ventana con deriva."),
             ("Si alguien reentrena", "la corrida se invalida."),
         ]),
         texto("La idea clave", "Si la exactitud se recupera con los pesos congelados, el cambio tuvo que ocurrir "
               "<b>en el tejido</b>, no en el software."),
     ]},

    {"id": "datos", "codigo": "05 · DATOS", "titulo": "Datos sintéticos con deriva",
     "sub": "8 canales, 2 clases, ventanas de 1 s",
     "bloques": [
         anim("datos", "Las series y el cambio", "Ocho canales; el color de fondo marca la clase. Al aplicar la deriva, la "
              "forma de los datos cambia y un clasificador fijo empieza a fallar."),
         texto("Por qué sintéticos", "Porque así se conoce la verdad: dónde empieza la deriva y cuánto cambia. Es una "
               "limitación declarada: el resultado no se extiende a datos reales ni a más clases."),
     ]},

    # ======================================================== columna 3
    {"id": "dishbrain", "codigo": "06 · DISHBRAIN", "titulo": "DishBrain: neuronas que juegan Pong",
     "sub": "Kagan et al., 2022 · Neuron · evidencia publicada",
     "bloques": [
         anim("pong", "Cómo funcionaba", "Zona sensorial: el estímulo codifica dónde está la pelota. Zona motora: la "
              "actividad mueve la paleta. Al fallar llega estímulo aleatorio; al acertar, predecible.", ilustracion=True),
         video("9ksLuRoEq6A", "Human brain cells in a dish learn to play Pong", "New Scientist", "1:00"),
         modelo("dishbrain", "Esquema 3D", "Arrastra para girar · rueda para acercar."),
         ficha("Qué reportó", [
             ("Material", "cultivo 2D de neuronas humanas (hiPSC) o de ratón sobre HD-MEA MaxOne."),
             ("Paradigma", "circuito cerrado con Pong simulado."),
             ("Resultado", "mejor desempeño con bucle cerrado que en los controles sin retroalimentación."),
             ("Plasticidad", "aumentó durante el juego."),
             ("Latencia y energía", "<span class='pill nr'>No reportadas</span>"),
         ]),
         fotos("Figuras del artículo", [I_KAGAN_F1, I_KAGAN_SEM]),
     ]},

    {"id": "brainoware", "codigo": "06 · BRAINOWARE", "titulo": "Brainoware: un organoide como reservorio",
     "sub": "Cai et al., 2023 · Nature Electronics · Indiana University y Cincinnati Children's",
     "bloques": [
         anim("reservorio", "Cómputo de reservorio", "La entrada perturba el organoide (reservorio); su actividad, ya "
              "transformada, la lee un clasificador. Solo se entrena la lectura.", ilustracion=True),
         ficha("Qué reportó", [
             ("Material", "organoide cerebral humano en 3D sobre HD-MEA."),
             ("Paradigma", "reservorio: el organoide transforma la entrada; se entrena solo la salida."),
             ("Tareas", "reconocimiento de voz (vocales de 8 hablantes) y predicción de una ecuación no lineal."),
             ("Plasticidad", "al bloquearla, la mejora con el entrenamiento se frenó."),
             ("Latencia y energía", "<span class='pill nr'>No reportadas</span>"),
         ]),
         modelo("brainoware", "Esquema 3D (esquema propio)", "Arrastra para girar · rueda para acercar."),
         texto("Diferencia con la propuesta", "Brainoware <b>entrena la lectura</b>. Aquí la lectura se congela: la "
               "pregunta es si el tejido se ajusta solo."),
         video("txtDpCLHUkU", "Here's How Biocomputing Works And Matters For AI", "Bloomberg Originals", "24:02",
               "Contexto general sobre biocómputo; no es un video específico de Brainoware."),
     ]},

    {"id": "neuroplatform", "codigo": "06 · INFRAESTRUCTURA", "titulo": "Neuroplatform (FinalSpark)",
     "sub": "Infraestructura, no evidencia de cómputo · Jordan et al., 2024",
     "bloques": [
         video("5wILRLhAq1g", "FinalSpark Neuroplatform used to control remotely the flight of a virtual butterfly",
               "FinalSpark", "1:21"),
         ficha("Cómo es", [
             ("Organoides", "16, en 4 MEA de 4 sitios con 8 electrodos cada uno."),
             ("Vida útil", "hasta unos 100 días sobre el MEA."),
             ("Mantenimiento", "incubadora y perfusión por microfluídica."),
             ("Acceso", "remoto, por internet, para grupos de investigación."),
         ]),
         fotos("Imágenes del artículo", [I_JORDAN_CHIP, I_JORDAN_MEA, I_JORDAN_SEM]),
         modelo("neuroplatform", "Esquema 3D", "Arrastra para girar · rueda para acercar."),
         fotos("Microfluídica: así se mantiene el tejido", [I_WM_MICROFLUIDICA]),
         video("7nRM247t4jM", "Can living neurons become a new computing substrate?", "FinalSpark", "1:12:59",
               "Charla completa, para profundizar."),
         aviso("Por qué está aparte en el cartel: demuestra que se puede <b>mantener y operar</b> organoides en un chip por "
               "meses, no que computen mejor."),
     ]},

    {"id": "nr", "codigo": "06 · NO REPORTADO", "titulo": "Latencia y energía: no reportadas",
     "sub": "Por qué el cartel no afirma ventaja frente al silicio",
     "bloques": [
         texto("Lo que falta", "Ni DishBrain ni Brainoware publicaron cuánto tarda el sistema en responder (latencia) ni "
               "cuánta energía consume el equipo completo: incubadora, perfusión, chip y computadora."),
         texto("Por qué importa", "Se repite que las neuronas son «más eficientes» que el silicio. Eso puede valer para el "
               "tejido aislado, pero sin medir el sistema completo no se puede afirmar. Por eso aquí energía y latencia "
               "quedan <b>fuera del estudio</b> y son la primera línea futura."),
         aviso("<span class='pill nr'>No reportado</span> = no aparece en el trabajo publicado. No significa que sea malo; "
               "significa que no se sabe."),
     ]},

    {"id": "limites", "codigo": "07 · LÍMITES", "titulo": "Lo que este estudio no puede decir",
     "sub": "Declarado antes de medir",
     "bloques": [
         ficha("Límites", [
             ("Energía y latencia", "fuera del estudio: no se afirma ventaja frente al silicio."),
             ("Potencia", "sin potencia confirmatoria: un positivo sería preliminar y exigiría réplica."),
             ("Tarea", "sintética y binaria: no se extrapola a datos reales ni a más clases."),
             ("Mecanismo", "la plasticidad se mide de forma indirecta; el mecanismo no queda demostrado."),
         ]),
         texto("Tres niveles de conclusión", "1) <b>Viabilidad:</b> ¿se puede ejecutar el protocolo y la lectura congelada "
               "se mantiene estable? 2) <b>Señal preliminar:</b> ¿hay diferencia direccional entre A y B? 3) "
               "<b>Confirmación:</b> requiere réplica. Este estudio aspira al primero y, con reservas, al segundo."),
     ]},

    {"id": "futuro", "codigo": "07 · SIGUIENTE PASO", "titulo": "Hacia dónde va el campo",
     "sub": "Medir energía y latencia · réplica con potencia · tarea no sintética",
     "bloques": [
         video("3KeC8gxopio", "This computer runs on living human brain cells", "Reuters", "2:34",
               "El CL1 de Cortical Labs: equipo comercial con neuronas humanas sobre chip."),
         video("yRV8fSw6HaE", "Living Human Brain Cells Play DOOM on a CL1", "Cortical Labs", "6:29"),
         texto("Ética", "El trabajo con tejido humano exige procedencia y consentimiento documentados, aprobación de un "
               "comité y datos abiertos. Las opiniones sobre la conciencia influyen en cómo se juzga este trabajo (Boyd et "
               "al., 2026; Milford, Shaw y Starke, 2023)."),
         fotos("", [I_WM_ETICA]),
         video("3dIjWDCchtc", "The future of organoid intelligence", "Frontiers Forum · Thomas Hartung y colegas",
               "1:24:52", "Para profundizar."),
     ]},
]

# Zonas del cartel que abren cada expediente (además de los atributos puestos en plantilla.py).
CREDITO_EXPEDIENTES = ("Expedientes interactivos: figuras de Kagan et al. (2022) y Jordan et al. (2024), CC BY 4.0; fotos "
                       "de Wikimedia Commons con la licencia indicada en cada pie; videos incrustados desde YouTube, de sus "
                       "canales originales. Animaciones: elaboración propia (las marcadas «ilustración» no son datos).")
