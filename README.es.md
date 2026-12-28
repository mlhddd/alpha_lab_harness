# AlphaLab

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español**

AlphaLab es un flujo de trabajo basado en PySim para investigar factores bursátiles en el mercado chino de acciones de clase A. El equipo investigador formula hipótesis, elige los controles y decide qué variantes conservar. Los agentes de IA implementan los factores, verifican los datos y el código, analizan las simulaciones históricas y evalúan los riesgos de la minería de datos. Cuando el equipo fija una versión, el agente de entrega la verifica y la sube.

[Scripts de Python](scripts/) · [Rentabilidades diarias de 7 factores](data/daily-returns.csv) · [Ganancias latentes y reversión](#chip-evolution) · [Plantilla del experimento (inglés)](docs/research-card.md#english) · [Resumen en PDF (inglés)](docs/brief-en.pdf)

## Proceso de investigación

<picture>
  <source media="(max-width: 560px)" srcset="docs/figures/workflow-en-mobile.svg">
  <img alt="Diagrama en inglés de las comprobaciones previas, las simulaciones, el análisis comparativo, la revisión y la entrega." src="docs/figures/workflow-en.svg" width="100%">
</picture>

**Diseño de candidatos** El equipo especifica cómo espera que se ordenen las acciones y en qué condiciones el factor debería superar a un control sencillo. Antes de cada prueba fija el período de estudio, la hora límite de disponibilidad de los datos, la ventana de ejecución y los criterios de selección. El agente de programación crea las variantes y sus configuraciones a partir de la versión de referencia elegida.

**Comprobaciones previas** Dos agentes trabajan en paralelo. Uno comprueba que todos los datos estuvieran disponibles cuando se generó la señal para evitar el sesgo de anticipación. El otro contrasta el código o la expresión con la interfaz, las reglas de los operadores y el diseño del experimento. Una prueba corta permite revisar la cobertura, las puntuaciones por acción y las posiciones.

**Análisis y revisión** PySim utiliza la composición histórica de cada universo. Las carteras de referencia y los índices de estilo compartidos se simulan una sola vez por universo y lote. Para las mismas fechas y el mismo universo, el agente compara cada variante con la versión de partida para medir el efecto de la revisión. También la compara con un control equivalente para aislar la contribución de la característica estudiada.

Otro agente revisa la complejidad del factor y el historial de pruebas. Compara parámetros, umbrales y condiciones con la versión de partida e identifica períodos o combinaciones que se han probado repetidamente en la misma muestra de desarrollo. Así detecta riesgos de sobreajuste y selección oportunista de resultados. **La revisión no utiliza resultados fuera de muestra.**

**Decisión y entrega** El equipo considera la revisión, el IC de rangos, las rentabilidades por deciles, los costes de negociación y la exposición a estilos. Puede elegir una versión de partida para la ronda siguiente, archivar el trabajo o fijar una versión. Las fechas utilizadas en la selección se excluyen de la validación independiente. El agente de entrega coteja el paquete con la versión fijada y solo sube las expresiones o el código que cumplen los requisitos de la plataforma de destino.

<a name="chip-evolution"></a>

## Ejemplo · Ganancias latentes, momentum y reversión

Si una acción cotiza por encima de su coste de adquisición estimado, ¿cabe esperar una reversión? Si el mercado en conjunto acumula ganancias latentes, ¿conviene seguir la tendencia? La primera pregunta se refiere a la continuidad de la subida de una acción. La segunda busca identificar qué acciones suelen destacar en cada entorno de mercado.

<p align="center">
<picture>
  <source media="(max-width: 640px)" srcset="docs/chip-evolution/tree-en-mobile.png">
  <img width="740" src="docs/chip-evolution/tree-en.png" alt="Árbol de investigación en inglés que muestra las hipótesis sobre acciones y mercado y los tres factores que combinan ambas perspectivas.">
</picture>
</p>

**Estudios por acción** Al limitar VWAPSign a las acciones que habían subido y acumulaban ganancias latentes, el equipo obtuvo VWAPUp. Otra línea partió de cambios bruscos entre ganancias y pérdidas. Al medir cuánto se alejaba cada acción de su nivel habitual, surgió VWAPDev.

**Estudios del mercado** Tras comparar actualizaciones mensuales, semanales y diarias, el equipo eligió la versión diaria de ChipSign. En la primera ronda incorporó un retroceso a corto plazo y un suavizado de tres días para obtener ChipRev3. En la segunda volvió a ChipSign y redujo el peso de las acciones populares con ganancias latentes. En la tercera aisló el efecto del ajuste. En la cuarta combinó la atención de los inversores con el aumento del coste de adquisición y obtuvo ChipAtt.

**Estudio conjunto** ChipDual surgió de un estudio independiente. Sin cambiar la clasificación del mercado, el equipo comparó la magnitud de la rentabilidad latente por acción, su signo y la proporción de títulos con ganancias. Eligió la magnitud de la rentabilidad latente.

### Resultados de los factores

| Factor | Rentabilidad anualizada | Sharpe | Fitness |
| :--- | ---: | ---: | ---: |
| VWAPSign | 18.36% | 3.52 | 1.90 |
| VWAPUp | 26.72% | 3.83 | 2.90 |
| VWAPDev | 21.58% | 4.16 | 2.43 |
| ChipSign | 17.36% | 1.75 | 1.50 |
| **ChipRev3** | **20.02%** | **2.39** | **2.12** |
| **ChipDual** | **9.69%** | **1.80** | **1.59** |
| **ChipAtt** | **11.57%** | **2.33** | **1.54** |

[Resumen](docs/chip-evolution/metrics.csv) · [Descargar el informe interactivo (chino)](https://github.com/mlhddd/alpha_lab_harness/raw/refs/heads/main/docs/chip-evolution/index.html) · [23 series diarias](docs/chip-evolution/daily-returns.csv) · [Métricas históricas recalculadas](docs/chip-evolution/historical-metrics.csv)

Abre el archivo HTML descargado en un navegador para alternar entre tres grupos, explorar las rentabilidades acumuladas y comparar pares de factores.

Las cifras del resumen de VWAPSign, VWAPUp y VWAPDev difieren de los valores recalculados a partir de las rentabilidades históricas. Las curvas y los mapas de calor utilizan las series históricas.

Las siete carteras utilizan datos de todas las acciones de clase A a las 10:00, con un coste de ida y vuelta de 0 puntos básicos. Seis series empiezan el 4 de enero de 2016 y ChipAtt el 6 de agosto de 2018. Todas terminan el 30 de junio de 2022. El CSV completo contiene 23 series distintas, incluidas simulaciones anteriores por períodos y sus controles. Las rentabilidades diarias se expresan como decimales. Una celda vacía indica una fecha sin cobertura. Un cero indica una rentabilidad observada del 0%.

### ¿Cuánto se parecen las rentabilidades?

<picture>
  <source media="(max-width: 560px)" srcset="docs/chip-evolution/heatmap-en-mobile.png">
  <img width="100%" src="docs/chip-evolution/heatmap-en.png" alt="Mapa de calor en inglés. En 946 sesiones comunes, 15 de los 21 pares tienen una correlación absoluta inferior a 0,30 entre sus rentabilidades brutas diarias.">
</picture>

[Correlaciones de los tres grupos](docs/chip-evolution/correlations.csv)

## Conclusiones de la investigación

El resultado más claro es que **la reversión de las acciones individuales se debilita cuando el mercado acumula ganancias latentes**. La conveniencia de seguir la tendencia o comprar tras una caída depende del horizonte de predicción, del control y de los costes de negociación.

### La reversión pierde fuerza, pero la evidencia de momentum sigue siendo incierta

En el conjunto de acciones de clase A, el IC de rangos medio diario entre la rentabilidad latente de cada acción y su rentabilidad al día siguiente fue de −0,0184 cuando el mercado registraba pérdidas latentes y de +0,0088 cuando registraba ganancias. La diferencia fue de 0,0272, con un intervalo del 95% de 0,0130 a 0,0414. El intervalo para los períodos de ganancias por separado va de −0,0019 a 0,0196 e incluye el cero. En los meses con ganancias latentes, una mayor ganancia del mercado tampoco predijo de forma sistemática un momentum más fuerte.

**Próxima prueba** Separar el signo del resultado latente del mercado de su magnitud y fijar los grupos antes de examinar datos nuevos.

### ¿Cuánto aporta el coste de adquisición?

En otra muestra de acciones de clase A observadas a las 10:00, ambas estrategias cambiaban de dirección según el mercado. Tras descontar 20 puntos básicos de ida y vuelta, la rentabilidad neta anualizada de ChipDual fue del 3,97%. El control basado en la simple variación del precio obtuvo un 5,11%, una ventaja de 1,14 puntos porcentuales. La comparación no demuestra que el coste de adquisición aporte información adicional para seleccionar acciones.

**Próxima prueba** Conservar una estrategia de reversión fija y un control basado en precios que cambie de dirección según el mercado. Medir por separado la contribución de cada cambio.

### Una mayor frecuencia de actualización puede costar más de lo que aporta

En las primeras simulaciones, al pasar de una actualización mensual a una diaria, la rentabilidad bruta anualizada subió del 11,73% al 12,28%. La rotación media diaria pasó del 6,81% al 21,97%. Con un coste de ida y vuelta de 20 puntos básicos, la rentabilidad neta anualizada cayó del 8,20% al 0,84%. Los tres primeros experimentos conjuntos también registraron pérdidas con ese coste. Una cartera puede superar a su control y aun así perder dinero.

**Próxima prueba** Comparar las rentabilidades netas y las mejoras netas respecto a los controles en las mismas fechas y el mismo universo. Contrastar los costes con el importe negociado en la simulación.

### Ideas relacionadas pueden generar carteras muy distintas

En 946 sesiones comunes, la correlación diaria entre VWAPSign y ChipDual fue de −0,003. Entre VWAPSign y VWAPDev fue de 0,892. Una correlación baja por sí sola no demuestra que los mecanismos económicos sean independientes.

**Próxima prueba** Examinar las posiciones comunes y las exposiciones a estilos de los pares con mayor correlación antes de evaluar si aportan información adicional.

Estos resultados proceden de muestras de desarrollo que se solapan y aún no cuentan con validación independiente. Las observaciones puntuales no verifican las restricciones por límites de precio, las ejecuciones parciales ni el traslado de órdenes pendientes a la sesión siguiente. Conviene interpretar por separado estos datos y las simulaciones anteriores por períodos.

[Notas de investigación (chino)](docs/chip-evolution/research-note.md) · [Notas en JSON](docs/chip-evolution/research-note.json) · [Ejemplo relacionado · Períodos de tenencia (inglés)](docs/chip-age/README.en.md)
