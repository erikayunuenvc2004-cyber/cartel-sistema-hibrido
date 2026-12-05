# -*- coding: utf-8 -*-
"""Contenido de la guía de estudio. Solo se citan las fuentes del cartel.
Donde algo es interpretación y no hallazgo publicado, el texto lo dice."""

TITULO = "Guía de estudio del cartel"
SUB = "De dónde viene esto, qué se sabe, qué no, y qué hay detrás de cada panel"
AUTORA = "Erika Yunuen Calderón Vázquez"
PIE = ("Maestría en Innovación en Tecnologías de la Información (MITI) · Universidad Tecnológica de Morelia<br>"
       "Transformación digital · Docente: Dr. José Luis Cendejas Valdez")

# Cada sección: (clase, contenido). p=párrafo, h1/h2/h3, ul=lista, cartel=caja de enlace al panel,
# nota=aviso, tabla=(encabezados, filas), cita=destacado
GUIA = [

("h1", "Cómo usar esta guía"),
("p", "Esta guía existe para que, cuando alguien se pare frente a tu cartel y pregunte «¿y por qué harías eso?», "
      "tengas la respuesta completa aunque en el cartel solo quepa una línea. Está ordenada como se construyó el "
      "argumento: primero el campo, después el problema, después por qué alguien mira hacia lo biológico, después "
      "lo que eso cuesta, y al final el cartel panel por panel."),
("p", "Cada vez que una sección corresponde a una parte del cartel, aparece una caja como la siguiente. Esa caja te "
      "dice qué panel resume ese tema, para que sepas en qué momento de la presentación necesitas este contexto."),
("cartel", ("00", "Ejemplo", "Así se ve el enlace entre la guía y el cartel.")),
("nota", "<b>Regla de honestidad que gobierna todo el proyecto.</b> En esta guía, como en el cartel, se separa lo que "
         "está publicado de lo que es decisión de diseño y de lo que es interpretación. Cuando algo no está medido en "
         "ningún trabajo citado, lo dice. Cuando una afirmación es mía y no de una fuente, lo dice también."),

("h1", "1. El punto de partida: neuronas sobre un chip"),
("h2", "1.1 Qué es una red neuronal viva en el laboratorio"),
("p", "Hay una técnica, vieja ya de décadas, que consiste en cultivar neuronas sobre una rejilla de electrodos. Esa "
      "rejilla se llama <i>matriz de microelectrodos</i> (MEA, por sus siglas en inglés). Cada electrodo puede hacer "
      "dos cosas: escuchar los disparos eléctricos de las neuronas que tiene encima, y aplicar un pulso para "
      "estimularlas. Nada más. Es importante empezar por ahí, porque todo lo demás —el juego de Pong, el "
      "reconocimiento de voz, la idea de un procesador biológico— se construye encima de esas dos operaciones."),
("p", "Cerina, Piastra y Frega (2023) revisan el estado de esta técnica y la sitúan como lo que es: un modelo de "
      "laboratorio establecido para investigación biomédica. No como una tecnología de cómputo. Esa distinción vale "
      "la pena memorizarla, porque es la frontera que el cartel se cuida de no cruzar."),
("h2", "1.2 De MEA a HD-MEA"),
("p", "La versión moderna es el HD-MEA: un chip CMOS con miles de electrodos en vez de decenas, fabricado con la misma "
      "tecnología que un sensor de cámara. Más electrodos significa poder elegir cuáles usar para estimular y cuáles "
      "para registrar, y poder seguir la actividad con mucho más detalle espacial. Los tres trabajos centrales que vas "
      "a citar —Kagan et al. (2022), Cai et al. (2023) y Jordan et al. (2024)— usan HD-MEA."),
("p", "Conviene que puedas definirlo con números, no solo con siglas. El MaxOne, el chip de referencia del protocolo, "
      "integra la electrónica CMOS debajo de los electrodos: 26 400 electrodos en unos 3,9 × 2,1 mm, separados 17,5 µm "
      "entre sí, de los cuales se registran hasta 1 024 a la vez. Esa separación es menor que el tamaño de una neurona, "
      "y por eso se habla de resolución subcelular."),
("h2", "1.3 De cultivo plano a organoide"),
("p", "Un cultivo clásico es una capa de neuronas: bidimensional. Un <i>organoide</i> es un agregado tridimensional "
      "que se obtiene diferenciando células madre pluripotentes inducidas (hiPSC) hasta que se organizan solas en una "
      "estructura con varios tipos celulares. No es un cerebro en miniatura, por más que esa frase aparezca en la "
      "prensa: no tiene la arquitectura, ni la vascularización, ni las entradas sensoriales de un cerebro. Es tejido "
      "nervioso humano que se organiza parcialmente por su cuenta."),
("p", "Los datos que debes tener a la mano: mide entre 300 y 500 micrómetros, contiene neuronas y glía, y en algunos "
      "protocolos llega a tener hasta cerca del 40 % de los axones mielinizados (Smirnova et al., 2023). Su límite "
      "físico más importante es la falta de vasos sanguíneos: el oxígeno solo llega por difusión, lo que mantiene "
      "sano un espesor de unos cientos de micrómetros; por encima de eso, el centro se necrosa. Por eso el diseño "
      "trabaja con organoides de unos 500 micrómetros y con perfusión."),
("p", "Jordan et al. (2024) trabajan con organoides de prosencéfalo derivados de células madre neurales de hiPSC, de "
      "alrededor de 500 micrómetros, colocados sobre MEA. Cuatro organoides por chip, cuatro chips: dieciséis en "
      "total. Ese es el orden de magnitud real del campo. No son miles; son dieciséis."),
("cartel", ("02", "Marco teórico", "Las tres microfotografías del cartel son exactamente esto: neuronas sobre "
            "electrodos (Kagan et al., 2022) y organoides sobre MEA (Jordan et al., 2024). El pie aclara que cada "
            "cultivo es distinto, que es la razón de que el lote entre en el análisis estadístico.")),

("h1", "2. Historia: de observar a cerrar el bucle"),
("p", "La historia que importa para tu cartel no es la del cultivo celular, sino la de una idea concreta: que si le "
      "das a una red de neuronas una consecuencia a sus disparos —una retroalimentación—, la red cambia. A esa idea "
      "se le llama <i>circuito cerrado</i> o <i>lazo cerrado</i>, y es la espina dorsal de todo el trabajo."),
("h2", "2.1 Chao, Bakkum y Potter (2008): redes encarnadas"),
("p", "El laboratorio de Steve Potter en Georgia Tech propuso tratar un cultivo neuronal como si tuviera un cuerpo: "
      "conectarlo a un entorno simulado o a un robot, de modo que la actividad del cultivo produjera un movimiento y "
      "el resultado del movimiento regresara como estímulo. A eso le llamaron <i>embodiment</i>, encarnación. En ese "
      "trabajo de 2008 mostraron que es posible moldear la actividad de la red hacia una conducta dirigida a una meta "
      "aplicando estimulación según el resultado."),
("p", "Esta es la fuente del concepto que tu cartel llama «retroalimentación según acierto». Quince años después, "
      "DishBrain es una versión mucho más sofisticada de la misma idea."),
("h2", "2.2 Buckley y Toyoizumi (2018): por qué cerrar el bucle cambia las cosas"),
("p", "Este trabajo es teórico y es, probablemente, el que más te conviene entender bien, porque es la objeción que "
      "un revisor te va a lanzar. Buckley y Toyoizumi muestran que la retroalimentación ambiental en lazo cerrado "
      "modula la ganancia neuronal y estabiliza la actividad de la red. Dicho sin tecnicismos: <b>el simple hecho de "
      "cerrar el bucle ya cambia el comportamiento de la red, independientemente de que haya aprendido algo</b>."),
("p", "La forma matemática de la idea es sencilla de enunciar: una retroalimentación negativa del entorno, con peso "
      "menor que cero, suprime las fluctuaciones intrínsecas del sistema. Funciona como un termostato: cuando la red "
      "se dispara de más, el entorno la regresa a un régimen estable."),
("cita", "Si cerrar el bucle cambia la actividad por sí mismo, entonces observar que una red con retroalimentación se "
         "comporta distinto que una red sin ella no demuestra aprendizaje. Demuestra que el bucle está cerrado."),
("p", "Por eso tu diseño experimental tiene un brazo B: el mismo cultivo, el mismo estímulo, sin retroalimentación. "
      "Sin ese brazo, cualquier diferencia que observes es atribuible al estímulo y no a la adaptación. Si alguien te "
      "pregunta por qué el control B es obligatorio, esta es la respuesta, y tiene fuente."),
("h2", "2.3 Tafazoli et al. (2020): aprender a controlar el cerebro"),
("p", "Este trabajo lleva la idea al tejido vivo con estimulación eléctrica adaptativa en lazo cerrado. Aporta al "
      "cartel el precedente metodológico: la estimulación estructurada según el resultado es una herramienta "
      "establecida, no una ocurrencia."),
("h2", "2.4 Kagan et al. (2022): DishBrain"),
("p", "Este es el trabajo que puso el tema en los periódicos. Un cultivo de neuronas —de ratón y de hiPSC— sobre un "
      "HD-MEA MaxOne, conectado a una versión simplificada del videojuego Pong. La posición de la pelota se traduce a "
      "estimulación eléctrica; la actividad de una región del cultivo mueve la paleta."),
("p", "La parte elegante es la retroalimentación, y conviene que te la sepas con números porque es el detalle que "
      "distingue a quien leyó el artículo de quien leyó el resumen. Cuando el cultivo acierta, recibe un estímulo "
      "<b>predecible</b>: 100 Hz durante 100 milisegundos. Cuando falla, recibe un estímulo <b>impredecible</b>: "
      "150 mV a 5 Hz en sitios elegidos al azar. La información de entrada se codifica por tasa y por lugar, entre "
      "4 y 40 Hz, con una amplitud de 75 mV."),
("p", "El razonamiento detrás de ese diseño viene del principio de energía libre, asociado a Karl Friston, que firma "
      "el artículo: un sistema que minimiza la sorpresa preferirá el estado predecible. Fallar produce caos; acertar "
      "produce orden. <b>Esto es un marco interpretativo, no un mecanismo demostrado</b>, y el cartel lo etiqueta "
      "así deliberadamente."),
("p", "El hallazgo que sí está medido: la plasticidad funcional del cultivo aumentó durante el juego en comparación "
      "con el reposo, y el desempeño fue mejor con retroalimentación que en los controles. El hallazgo que está "
      "<i>en el título</i> y que es profundamente discutido: la palabra «sentience», sintiencia. Milford, Shaw y "
      "Starke (2023) dedican un artículo entero a los problemas éticos y conceptuales de ese tipo de afirmación. "
      "Si en tu presentación alguien te dice «¿no es ese el experimento de las neuronas conscientes?», la respuesta "
      "profesional es que esa interpretación es del artículo original, que ha sido criticada en la literatura ética, "
      "y que tu trabajo no depende de ella en absoluto."),
("h2", "2.5 Habibollahi et al. (2023)"),
("p", "Del mismo grupo. Muestra que durante la presentación estructurada de información aparecen dinámicas críticas "
      "en estas redes encarnadas. Refuerza lo de Buckley y Toyoizumi desde la evidencia: la estructura del estímulo "
      "cambia el régimen dinámico de la red."),
("h2", "2.6 Cai et al. (2023): Brainoware"),
("p", "Aquí cambia la estrategia. En lugar de entrenar al tejido, lo usan como <i>reservorio</i>. Un reservorio es un "
      "sistema dinámico complejo en el que metes una señal, dejas que la revuelva de maneras no lineales, y entrenas "
      "únicamente una capa de lectura sencilla sobre lo que sale. El reservorio no se entrena; se aprovecha."),
("p", "Montaron un organoide humano sobre un HD-MEA y lo aplicaron a tareas como reconocimiento de voz. Y aquí está "
      "el dato que más vale de todo el artículo para tu argumento: cuando bloquearon la plasticidad con K252a, la "
      "mejora con el entrenamiento se detuvo. Es la evidencia más directa que existe de que el cambio de desempeño "
      "depende de que el tejido pueda cambiar, y no solo de que la capa de lectura se esté ajustando."),
("cita", "Ese experimento con K252a es tu mejor carta. Es el eslabón de la cadena causal que sí tiene apoyo "
         "experimental, aunque sea indirecto."),
("h2", "2.7 Jordan et al. (2024): Neuroplatform"),
("p", "Este no es un trabajo de cómputo, es un trabajo de infraestructura, y por eso en tu cartel aparece aparte y "
      "no como evidencia. Construyeron una plataforma de acceso remoto que mantiene dieciséis organoides vivos sobre "
      "cuatro MEA, con perfusión, control ambiental y cambio de medio semanal, con una vida útil de hasta unos cien "
      "días. De aquí salen dos parámetros concretos que tu protocolo adopta: el umbral de detección de espigas en "
      "seis veces la mediana de la desviación estándar, y el pulso de prueba bifásico de 20 Hz durante 500 "
      "milisegundos."),
("p", "La lección práctica: lo difícil de este campo no es la idea, es mantener el tejido vivo y estable el tiempo "
      "suficiente para medir algo. Cien días suena a mucho hasta que recuerdas que una sola corrida experimental "
      "necesita semanas y que los organoides se mueren."),
("h2", "2.8 La vía paralela: electrónica orgánica"),
("p", "Krauhausen et al. (2024) representan la otra manera de perseguir el mismo objetivo: no usar tejido vivo, sino "
      "fabricar materiales —polímeros conductores— que imiten propiedades neuronales. Conviene que lo tengas presente "
      "porque es la pregunta obvia del público: «¿y por qué no hacerlo con materiales, sin el problema ético y sin "
      "mantener nada vivo?». Es una pregunta legítima y no tienes que ganarla; basta con reconocer que son dos "
      "apuestas distintas sobre el mismo problema."),
("h2", "2.9 Dónde está el campo hoy"),
("p", "Dos revisiones te dan el panorama: Halužan Vasle y Moškon (2024) sobre redes neuronales biológicas sintéticas, "
      "y Talavera y Ulmann (2025) sobre cómputo con organoides. Si solo vas a leer dos cosas completas además de "
      "Kagan y Cai, que sean estas dos."),
("cartel", ("06", "Estado del arte", "La tabla del cartel es el resumen de esta sección entera. Las "
            "dos primeras columnas son DishBrain y Brainoware, con lo que efectivamente midieron. La tercera son tus "
            "decisiones, sin resultados. La banda superior lo separa para que nadie los lea como equivalentes.")),

("h1", "3. La problemática: la deriva"),
("h2", "3.1 Qué es la deriva de datos"),
("p", "Un clasificador se entrena con datos que vienen de cierta distribución. Si con el tiempo esa distribución "
      "cambia —un sensor se ensucia, la temperatura ambiente sube, el proceso que se mide se desgasta—, el modelo "
      "sigue aplicando la regla que aprendió a datos que ya no se parecen a los de antes. Pierde exactitud. A eso se "
      "le llama deriva, y no es un caso raro: es la condición normal de cualquier sistema que lleve tiempo "
      "funcionando."),
("h2", "3.2 Por qué duele"),
("p", "La solución estándar es reentrenar. Reentrenar exige tres cosas que no siempre se tienen: datos nuevos "
      "<i>etiquetados</i>, alguien que los etiquete, y tiempo y energía de cómputo. En instalaciones con muchos "
      "sensores, ese ciclo se vuelve un costo permanente. De ahí la pregunta de fondo: ¿existe un sistema que se "
      "reacomode solo al cambio, sin que haya que decirle cuál es la respuesta correcta?"),
("h2", "3.3 Por qué alguien mira hacia lo biológico"),
("p", "Porque el tejido nervioso hace, de manera nativa, algo que a un modelo artificial hay que ordenarle: cambiar "
      "sus conexiones en respuesta a la actividad. A eso se le llama plasticidad. La apuesta —y es una apuesta, no un "
      "hecho— es que un sistema cuyo sustrato es plástico podría reacomodarse a la deriva sin que nadie reentrene "
      "nada, porque el reacomodo ocurre en el sustrato y no en el software."),
("p", "Hay una segunda razón, más concreta, para hablar de deriva en este campo: los propios registros crónicos de "
      "tejido vivo son inestables. Las conexiones cambian continuamente, de modo que la deriva no es un accidente del "
      "experimento sino una propiedad del sustrato. Esa es la justificación correcta para mirar hacia lo biológico. "
      "La incorrecta sería sugerir que el tejido rinde más que el silicio: ningún trabajo lo ha reportado y una "
      "tarjeta gráfica comercial supera hoy con holgura a cualquier organoide."),
("nota", "Fíjate en la forma de ese argumento: es una <b>hipótesis plausible</b>, no una observación. Nadie ha "
         "demostrado que un organoide se readapte a una deriva con la lectura congelada. Eso es, exactamente, lo "
         "que tu cartel propone poner a prueba. El valor de tu trabajo está en formular bien la prueba, no en "
         "anticipar su resultado."),
("cartel", ("01", "Introducción", "El panel de apertura comprime esta sección en un párrafo y la convierte en la "
            "pregunta de investigación. El párrafo de «Alcance» existe para impedir que el lector dé por hecho lo que "
            "todavía no se sabe.")),

("h1", "4. El argumento biológico, desarmado"),
("h2", "4.1 La cadena causal y su eslabón débil"),
("p", "El argumento tiene tres eslabones: <b>actividad → plasticidad → adaptación</b>. La actividad son las espigas "
      "transitorias que registran los electrodos. La plasticidad es un cambio en los pesos sinápticos o en las "
      "respuestas del tejido. La adaptación es una reorganización sostenida que, en tu experimento, se observaría como "
      "la recuperación de la exactitud con la lectura congelada."),
("p", "Una imagen que ayuda a explicarlo es la de un río. La actividad es el agua que corre después de una tormenta: "
      "es transitoria. La plasticidad es el agua erosionando las rocas: un cambio estructural a corto plazo. La "
      "adaptación es el río cambiando de cauce de forma duradera."),
("p", "El nivel de evidencia de cada eslabón es distinto, y tienes que decirlo con exactitud. La actividad tiene "
      "evidencia sólida. La plasticidad tiene evidencia parcial: aumentó durante el juego en DishBrain (Kagan et al., "
      "2022) y bloquearla detuvo la mejora en Brainoware (Cai et al., 2023). La adaptación a largo plazo no tiene "
      "evidencia publicada: es lo que tu experimento pondría a prueba."),
("p", "Saber esto de memoria te protege de la trampa más común en este tema, que es deslizarse del primer eslabón al "
      "tercero sin notarlo y terminar afirmando que los organoides aprenden a adaptarse. Nadie lo ha mostrado."),
("h2", "4.2 Los cuatro conceptos que no se deben confundir"),
("tabla", (["Concepto", "Qué es exactamente", "Error típico"],
  [["Actividad", "Disparos eléctricos registrados por los electrodos.",
    "Leer actividad como si fuera procesamiento de información."],
   ["Plasticidad", "Cambio medible en las conexiones o en las respuestas del tejido.",
    "Leer plasticidad como aprendizaje."],
   ["Adaptación", "Mejora del desempeño después de un cambio en las condiciones.",
    "Suponer que toda mejora es adaptación y no deriva del equipo."],
   ["Aprendizaje", "Mejora que persiste cuando se retira la retroalimentación. Es un término conductual; el cartel no "
    "lo usa ni lo evalúa.", "Llamar aprendizaje a algo que solo ocurre mientras el bucle está cerrado."]])),
("p", "El cartel pone estos cuatro conceptos en recuadros separados precisamente porque la confusión entre ellos es "
      "el error dominante en la divulgación de este campo. Si en la presentación logras que tu público salga "
      "distinguiendo actividad de aprendizaje, ya hiciste una contribución."),
("cartel", ("02", "Marco teórico", "Los cuatro recuadros de conceptos y la caja de cadena causal son esta "
            "sección. Es el panel que más te conviene tener dominado, porque es donde se juega el rigor del trabajo.")),

("h1", "5. Pros y contras, sin adornos"),
("h2", "5.1 Lo que juega a favor"),
("ul", ["El sustrato es plástico de manera nativa: no hay que programar el mecanismo de cambio, ya está ahí.",
        "Hay precedente experimental de que la retroalimentación estructurada modifica el tejido (Kagan et al., 2022; "
        "Cai et al., 2023).",
        "La estrategia de reservorio permite aprovechar el tejido sin tener que entrenarlo, lo que reduce el número "
        "de cosas que hay que controlar (Cai et al., 2023).",
        "Existe infraestructura real y accesible de forma remota, lo que hace que el experimento sea planteable y no "
        "ciencia ficción (Jordan et al., 2024).",
        "La pregunta es falsable: se puede diseñar un experimento que la responda en un sentido o en otro."]),
("h2", "5.2 Lo que juega en contra"),
("ul", ["Nadie ha reportado latencia ni consumo energético de un sistema de estos. Sin esos dos números, cualquier "
        "comparación con electrónica convencional es retórica.",
        "El costo de operación es alto y no baja: cultivo, perfusión, control de temperatura, pH y CO₂, el chip, y "
        "personal con formación en electrofisiología y cultivo celular.",
        "El tejido se muere. La atrición no es un contratiempo, es una variable del diseño.",
        "Cada cultivo es distinto del siguiente, incluso dentro del mismo lote. La variabilidad biológica obliga a "
        "modelos estadísticos que la absorban y a tamaños de muestra que casi nunca se alcanzan.",
        "El operador humano toma decisiones durante el experimento, y esas decisiones pueden crear por sí solas el "
        "efecto que se busca medir.",
        "Hay un problema ético abierto sobre el estatus de estos tejidos que no se resuelve ignorándolo "
        "(Milford, Shaw y Starke, 2023; Boyd et al., 2026)."]),
("h2", "5.3 Lo que simplemente no se sabe"),
("p", "No se sabe si la plasticidad inducida se traduce en recuperación de una métrica de desempeño. No se sabe "
      "cuánto dura el efecto. No se sabe si escala a tareas no sintéticas. No se sabe cuánta energía consume el bucle "
      "completo. Decir «no se sabe» en una presentación no es debilidad: es la única respuesta correcta cuando no hay "
      "dato, y un comité lo nota."),
("cartel", ("07", "Conclusiones", "El panel de cierre es esta sección reducida a cuatro líneas y una "
            "conclusión. Es, deliberadamente, el panel menos triunfalista del cartel.")),

("h1", "6. Cómo una idea se convierte en un experimento"),
("p", "Esta sección es la que más te va a servir si el jurado es técnico, porque es donde tu trabajo deja de ser una "
      "revisión bibliográfica y se vuelve una propuesta propia."),
("h2", "6.1 La pregunta falsable"),
("p", "La pregunta del cartel es deliberadamente estrecha: si un organoide en circuito cerrado, con la capa de "
      "lectura entrenada antes de la deriva y después congelada, recupera una exactitud predefinida antes que sus "
      "controles y no peor que una red artificial reentrenada en línea."),
("p", "Cada pieza de esa frase está puesta por una razón. <b>Lectura congelada</b>: si pudieras reentrenar el "
      "clasificador, la recuperación podría venir del software y no del tejido; congelarla es lo que convierte el "
      "experimento en una prueba del sustrato. <b>Exactitud predefinida</b>: el criterio se fija antes de mirar los "
      "datos, para que nadie elija después el umbral que le conviene. <b>Antes que sus controles</b>: la comparación, "
      "no el valor absoluto, es lo que informa."),
("h2", "6.2 Los cinco brazos, y por qué E es el que decide"),
("tabla", (["Brazo", "Qué es", "Qué controla"],
  [["A", "Circuito cerrado con retroalimentación.", "Es la condición experimental."],
   ["B", "Mismo cultivo y mismo estímulo, sin retroalimentación.",
    "Separa el efecto de la retroalimentación del efecto de estimular."],
   ["C", "Sin estímulo.", "Detecta si la «recuperación» era deriva del propio equipo."],
   ["D", "Red artificial congelada.", "Referencia inferior. Empeora por construcción."],
   ["E", "Red artificial reentrenada en línea.", "El estándar real que habría que igualar."]])),
("p", "El brazo D es una trampa y conviene que la veas antes de que te la señalen: comparar tu organoide contra una "
      "red artificial que fue deliberadamente congelada es ganar una carrera contra alguien amarrado. Una red "
      "congelada pierde exactitud porque se congeló, no porque sea de silicio. El comparador que da información "
      "es E, la red reentrenada en línea, porque es lo que de verdad usarías si el problema fuera tuyo."),
("cita", "Si A supera a B pero queda muy por debajo de E, el resultado sería adaptación biológica sin relevancia "
         "práctica. Y habría que reportarlo así."),
("h2", "6.3 Definir «recuperación» antes de medirla"),
("p", "Una palabra como «se recupera» no significa nada hasta que se vuelve un número. En el cartel significa: la "
      "exactitud balanceada, calculada sobre una ventana deslizante de veinte ventanas consecutivas, alcanza al "
      "menos el 90 % de la mediana previa a la deriva <b>del mismo organoide</b>, y se mantiene diez ventanas."),
("p", "Tres decisiones ahí dentro. La línea base es por organoide y no global, porque los cultivos no son "
      "comparables entre sí. Los números veinte y diez son convenciones fijadas de antemano: veinte suaviza el ruido, "
      "diez exige que el efecto persista. Y si la exactitud alcanza el umbral y después vuelve a caer, se registra "
      "como recuperación transitoria y no cuenta como evento."),
("h2", "6.4 Censura: por qué no basta un promedio"),
("p", "Si un organoide se muere en la sesión tres, no tienes su tiempo de recuperación. Tampoco puedes borrarlo, "
      "porque morirse podría estar relacionado con el tratamiento. A ese dato incompleto —sé que no había recuperado "
      "hasta aquí, no sé qué habría pasado después— se le llama observación censurada, y es el pan de cada día del "
      "análisis de supervivencia."),
("p", "Por eso el análisis es un modelo de riesgos proporcionales de Cox con fragilidad compartida por lote y por "
      "organoide, y no un modelo lineal mixto. El desenlace no es un número, es un tiempo que a veces no llegas a "
      "observar. Si te preguntan por qué Cox, esta es la respuesta en una frase: porque el desenlace es un tiempo "
      "censurado."),
("p", "Un ejemplo para explicarlo: mides el tiempo hasta que un organoide recupera la exactitud, pero el organoide "
      "muere en la sesión tres por necrosis. Sabes que no se había recuperado hasta ese momento, pero no cuándo lo "
      "habría hecho. Un ANOVA no puede usar ese dato; el modelo de Cox sí. Además, el término de fragilidad por lote "
      "absorbe la variabilidad biológica entre cultivos, que es justamente la objeción más previsible del jurado."),
("h2", "6.5 La potencia: el límite que define todo lo demás"),
("p", "Esta es la parte incómoda y hay que decirla primero, antes de que la encuentren. Con doce organoides en tres "
      "lotes y una atrición esperada del 30 %, quedan alrededor de dieciséis eventos por comparación. Con ese número "
      "de eventos, el efecto más pequeño que el estudio podría detectar es una razón de riesgo cercana a cuatro: un "
      "efecto enorme, implausible en biología."),
("p", "La consecuencia es doble y simétrica, y ahí está la honestidad del asunto. <b>Un resultado nulo no refutaría "
      "la hipótesis</b>, porque podría deberse a falta de potencia. Pero <b>un resultado positivo tampoco la "
      "confirmaría</b>: solo justificaría una réplica con más organoides. La conclusión válida del estudio se limita "
      "a si el protocolo es ejecutable, si la lectura congelada se mantiene estable y si el desenlace se puede medir "
      "sin ambigüedad."),
("nota", "Decir esto <b>antes</b> de recoger datos es lo que separa una limitación declarada de una excusa. Si la "
         "falta de potencia solo se menciona cuando el resultado sale mal, se convierte en red de seguridad retórica. "
         "Por eso está impresa en el cartel."),
("h2", "6.6 El sesgo humano y cómo se ataja"),
("p", "En un experimento así, una persona decide si un cultivo sirve, si una sesión se descarta, si una corrida se "
      "detiene. Si esa persona sabe qué brazo está mirando y cómo va el desempeño, sus decisiones pueden fabricar el "
      "resultado sin ninguna mala intención."),
("p", "La solución del cartel es partir la supervisión en dos. La supervisión de seguridad cuida el cultivo, puede "
      "pausar por bienestar del tejido o fallo del equipo, y no ve ni el brazo ni el desempeño. La supervisión "
      "científica aplica los criterios de inclusión y exclusión sobre datos anonimizados, sin etiqueta de brazo y "
      "antes de ver el desenlace, y no toca el cultivo. Todo queda en una bitácora que solo admite añadir, que se "
      "publica con los datos. Y al final se recalcula el resultado incluyendo todo lo excluido: si la conclusión "
      "cambia, se reporta como no concluyente."),
("cartel", ("04", "Diseño experimental", "Todo este capítulo es el panel 04. Es el panel más denso del cartel y el "
            "que más preguntas técnicas va a atraer. El panel 05 complementa con los parámetros concretos; el detalle "
            "completo está en la página de bibliografía del sitio.")),

("h1", "7. El cartel, panel por panel"),
("p", "Esta sección es para repasar el día de la presentación. Para cada panel: qué dice, de dónde sale, y qué hacer "
      "si te preguntan."),

("h3", "Panel 01 · Introducción"),
("p", "<b>Qué dice.</b> Que los clasificadores pierden exactitud cuando cambia la distribución de los datos, que el "
      "trabajo propone un diseño experimental para evaluar si un organoide recupera la exactitud sin reentrenar su "
      "lectura, y que no se reportan resultados. Incluye la pregunta de investigación, los antecedentes y el alcance."),
("p", "<b>De dónde sale.</b> Secciones 3 y 4 de esta guía."),
("p", "<b>Si te preguntan «¿y ya lo hicieron?»</b> No. Esto es el diseño. Aquí ningún organoide ha clasificado nada. "
      "Dilo sin rodeos; es la frase que te da credibilidad para todo lo demás."),

("h3", "Panel 02 · Marco teórico"),
("p", "<b>Qué dice.</b> Los cuatro conceptos, la cadena causal con su eslabón débil señalado, y las tres "
      "microfotografías del sustrato real."),
("p", "<b>De dónde sale.</b> Secciones 1 y 4."),
("p", "<b>Si te preguntan «¿entonces el organoide aprende?»</b> No se afirma, y el cartel distingue cuatro cosas "
      "que suelen confundirse. Si te preguntan qué eslabón tiene sustento, responde con precisión: la actividad tiene "
      "evidencia sólida, la plasticidad evidencia parcial (Kagan et al., 2022; Cai et al., 2023) y la adaptación a "
      "largo plazo es, por ahora, teórica."),

("h3", "Panel 03 · Metodología"),
("p", "<b>Qué dice.</b> Los cuatro pilares del montaje y el diagrama del bucle en seis pasos."),
("p", "<b>De dónde sale.</b> Secciones 1 y 2, más los parámetros de Kagan et al. (2022)."),
("p", "<b>Si te preguntan «¿por qué los mismos electrodos estimulan y registran?»</b> Porque es lo que hace un "
      "HD-MEA y es como está montado en los trabajos de referencia. El costo es que después de cada pulso hay una "
      "ventana de artefacto que se descarta."),

("h3", "Panel 04 · Diseño experimental"),
("p", "<b>Qué dice.</b> Las dos hipótesis, los cinco brazos, la definición de recuperación, el análisis, el límite de "
      "potencia y las dos supervisiones."),
("p", "<b>De dónde sale.</b> Sección 6 completa."),
("p", "<b>Si te preguntan «¿por qué no más organoides?»</b> Porque doce es lo que permite la infraestructura y el "
      "presupuesto realista, y por eso el estudio se declara de viabilidad y no confirmatorio. No lo defiendas como "
      "si fuera suficiente; recoñócelo como el límite que es."),

("h3", "Panel 05 · Arquitectura del sistema"),
("p", "<b>Qué dice.</b> Los parámetros del montaje y el modelo tridimensional de las cinco capas del sistema."),
("p", "<b>De dónde sale.</b> Los parámetros vienen de Kagan et al. (2022) y Jordan et al. (2024); el modelo es "
      "elaboración propia."),
("p", "<b>Si te preguntan por el modelo 3D.</b> Es un esquema conceptual, no está a escala y no demuestra nada; "
      "sirve para enseñar cómo se conectan las piezas que están listadas al lado."),

("h3", "Panel 06 · Estado del arte"),
("p", "<b>Qué dice.</b> La comparación entre DishBrain, Brainoware y tu propuesta, con una banda que separa lo "
      "publicado de lo que es diseño sin datos."),
("p", "<b>De dónde sale.</b> Sección 2."),
("p", "<b>Si te preguntan por latencia o energía.</b> Ni DishBrain ni Brainoware las reportaron, y tu estudio no las "
      "mide. Por eso el cartel no afirma ninguna ventaja frente al silicio. Es la respuesta completa; no la adornes."),

("h3", "Panel 07 · Conclusiones"),
("p", "<b>Qué dice.</b> Los cuatro límites, la conclusión, el trabajo futuro y el código QR al cartel interactivo, "
      "desde donde se consulta la bibliografía completa."),
("p", "<b>De dónde sale.</b> Secciones 5 y 6.5."),
("p", "<b>Si te preguntan «¿para qué sirve entonces?»</b> Para convertir una idea que circula en divulgación en una "
      "prueba que se puede ejecutar y que puede salir mal. Eso es la contribución: el diseño, no el resultado."),

("h1", "8. Las preguntas difíciles"),
("tabla", (["Te preguntan", "Respondes"],
  [["¿Esto no es ya un cerebro pensando?",
    "No. Es tejido nervioso sobre electrodos. No tiene arquitectura cerebral, ni vascularización, ni entradas "
    "sensoriales. Y el cartel no hace ninguna afirmación sobre cognición."],
   ["¿No es más eficiente que una computadora?",
    "No se sabe: nadie ha reportado latencia ni consumo en estos sistemas, y este estudio no los mide. Por eso el "
    "cartel no lo afirma."],
   ["¿Qué pasa si el resultado sale positivo?",
    "Sería evidencia preliminar que justifica una réplica con más potencia. No confirmaría la hipótesis."],
   ["¿Y si sale negativo?",
    "Tampoco la refutaría. Podría ser falta de potencia, mortalidad, heterogeneidad entre lotes o seguimiento corto."],
   ["¿No es poco original? Ya existe DishBrain.",
    "DishBrain mostró adaptación en un videojuego con cultivo plano. Aquí la pregunta es otra: recuperación frente a "
    "deriva, con la lectura congelada y contra un comparador reentrenado en línea. Nadie lo ha hecho."],
   ["¿Es ético?",
    "Es una pregunta abierta en la literatura. Hay consentimiento y procedencia documentados, aprobación de comité y "
    "datos abiertos. Y hay trabajo publicado que discute el problema de fondo, que no se resuelve con un protocolo."],
   ["¿Cómo piensan escalar el organoide a millones de neuronas si se necrosa en el centro?",
    "Tiene razón: sin vascularización, la difusión de oxígeno limita el tejido sano a unos cientos de micrómetros. "
    "Por eso el diseño se limita a organoides de unos 500 micrómetros con perfusión. El escalamiento no es objeto "
    "de este estudio."],
   ["¿Cómo garantizan que el organoide del brazo A es equivalente al del brazo E?",
    "No se asume. Velasco et al. (2019) mostraron que se puede obtener diversidad celular reproducible con protocolos "
    "estrictos, pero Bhaduri et al. (2020) reportaron que el estrés celular del cultivo altera la especificación. Por "
    "esa variabilidad, los brazos se asignan al azar dentro de cada lote y el modelo de Cox incluye fragilidad por lote."],
   ["¿Se puede controlar la arquitectura tridimensional del organoide?",
    "En la literatura actual eso aún no está resuelto. Es preferible decirlo así que inventar una respuesta."],
   ["¿Por qué no usar electrónica neuromórfica?",
    "Es la apuesta alternativa al mismo problema, y es legítima. Son dos caminos distintos; este cartel no sostiene "
    "que el biológico sea mejor."]])),

("h1", "9. Lo que no debes afirmar"),
("p", "Seis frases que invalidarían el rigor del cartel si se te escapan en la presentación:"),
("ul", ["«El organoide aprende.» No está medido. Di plasticidad, o di adaptación, según corresponda.",
        "«Es más eficiente que el silicio.» No hay dato de energía en ninguna fuente citada.",
        "«Es más rápido.» No hay dato de latencia.",
        "«Demostramos que…» No se demuestra nada: es un diseño sin ejecutar.",
        "«Es una alternativa a los sistemas actuales.» Sería una conclusión que ningún dato disponible sostiene.",
        "Parámetros que no están en tus fuentes. Cita solo los del protocolo: codificación de 4 a 40 Hz y 75 mV, "
        "retroalimentación de 100 Hz por 100 ms o de 5 Hz y 150 mV, y pulso de prueba de 20 Hz durante 500 ms."]),
("nota", "La banda bajo el título del cartel dice exactamente esto por escrito. Si en algún momento de tu "
         "presentación una frase tuya contradice esa banda, el cartel te está desmintiendo a ti."),

("h1", "10. Glosario"),
("tabla", (["Término", "Definición"],
  [["MEA / HD-MEA", "Matriz de microelectrodos. La versión HD es un chip CMOS con miles de electrodos que estimulan y "
    "registran."],
   ["Organoide", "Agregado tridimensional de tejido nervioso derivado de células madre. No es un cerebro en "
    "miniatura."],
   ["hiPSC", "Células madre pluripotentes inducidas humanas: células adultas reprogramadas para poder diferenciarse."],
   ["Codificación por tasa", "Convertir un valor numérico en una frecuencia de estímulo."],
   ["Lectura congelada", "Los pesos del clasificador se fijan antes de la deriva y no se vuelven a tocar."],
   ["Reservorio", "Sistema dinámico que transforma la entrada; solo se entrena la capa de salida."],
   ["Plasticidad", "Capacidad del tejido de cambiar sus conexiones o respuestas con la actividad."],
   ["Espiga", "Disparo eléctrico de una neurona, detectado al cruzar un umbral."],
   ["Separación de espigas", "Asignar cada disparo a una neurona concreta. En este protocolo no se hace, a propósito."],
   ["Exactitud balanceada", "Promedio de aciertos por clase; no se deja engañar por clases desbalanceadas."],
   ["Censura a la derecha", "Observación incompleta: se sabe que el evento no había ocurrido hasta cierto momento."],
   ["Modelo de Cox", "Modelo estadístico para tiempos hasta un evento, que admite observaciones censuradas."],
   ["Fragilidad compartida", "Término del modelo que absorbe la variación entre lotes y entre organoides."],
   ["Razón de riesgo", "Cuánto más rápido ocurre el evento en un grupo que en otro."],
   ["No inferioridad", "Prueba de que algo no es peor que la referencia por más de un margen fijado de antemano."],
   ["Atrición", "Pérdida de unidades experimentales durante el estudio."],
   ["Prerregistro", "Depositar hipótesis, criterios y análisis antes de recoger datos."],
   ["Principio de energía libre", "Marco teórico según el cual un sistema prefiere estados predecibles. "
    "Interpretativo, no demostrado."]])),
]
