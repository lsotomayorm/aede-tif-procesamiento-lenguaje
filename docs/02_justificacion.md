<!-- Dueño: Integrante 2.
CONTRATO:
- [ ] Por qué las cadenas de Markov encajan con el texto (memoria limitada / contexto local).
- [ ] Ventajas computacionales: rapidez, bajo costo, interpretabilidad.
- [ ] Limitaciones frente a redes neuronales modernas (contexto largo, dispersión de datos).
- [ ] Cuadro comparativo Markov vs. enfoques modernos (RNN/LSTM, Transformers).
Imágenes: docs/img/02-*.png

-->
# 2. Justificación y relación con computación

## 2.1 Por qué Markov para texto

Las cadenas de Markov son una alternativa para la generación automática de texto porque permiten calcular la probabilidad de que una palabra aparezca después de otra, utilizando como referencia las palabras anteriores.

Este enfoque se basa en la propiedad de memoria limitada, que establece que el siguiente estado depende únicamente de una cantidad determinada de estados anteriores y no de toda la secuencia. En el procesamiento de texto, esto permite utilizar modelos de tipo n-grama, donde se consideran las últimas palabras para calcular la probabilidad de la siguiente.

Por ejemplo, en un modelo de segundo orden, la siguiente palabra se determina considerando las dos palabras anteriores. De esta manera, el modelo aprende qué palabras suelen aparecer después de determinadas secuencias.

Su utilidad consiste en generar texto a partir de patrones y probabilidades aprendidas de un conjunto de documentos, sin necesitar una arquitectura compleja.

## 2.2 Ventajas computacionales

Las cadenas de Markov presentan varias ventajas desde el punto de vista computacional:

- **Rapidez de entrenamiento:** el modelo puede construirse contando las frecuencias de aparición de palabras y secuencias dentro de un conjunto de textos.
- **Bajo consumo de recursos:** no necesita grandes cantidades de memoria ni procesadores especializados para entrenarse y generar texto.
- **Implementación sencilla:** puede desarrollarse mediante estructuras básicas como diccionarios, tablas de frecuencias y distribuciones de probabilidad.
- **Generación rápida:** una vez construido el modelo, seleccionar la siguiente palabra requiere consultar las probabilidades asociadas al contexto actual.
- **Interpretabilidad:** es posible observar las frecuencias y probabilidades utilizadas para determinar qué palabra puede aparecer a continuación.

Estas características hacen que las cadenas de Markov sean útiles en aplicaciones pequeñas, experimentos académicos y sistemas donde se busca generar texto con recursos computacionales limitados.

## 2.3 Limitaciones

A pesar de sus ventajas, las cadenas de Markov presentan limitaciones importantes cuando se utilizan para generar lenguaje natural:

- **Contexto limitado:** únicamente consideran una cantidad determinada de palabras anteriores, por lo que pueden perder información importante de partes anteriores del texto.
- **Coherencia a largo plazo:** pueden generar oraciones aceptables, pero tienen dificultades para mantener un tema o una idea durante varios párrafos.
- **Comprensión del significado:** el modelo trabaja con frecuencias y probabilidades, no con una comprensión semántica real del lenguaje.
- **Dependencia de los datos:** si una secuencia no aparece en el conjunto de entrenamiento, el modelo puede tener dificultades para determinar qué palabra debería continuarla.
- **Repetición de patrones:** puede producir frases repetitivas o combinaciones poco naturales cuando existen pocas alternativas para un contexto determinado.

Estas limitaciones hacen que las cadenas de Markov sean menos adecuadas para tareas que necesitan comprender relaciones complejas, mantener conversaciones extensas o generar textos con una coherencia profunda.

## 2.4 Markov vs. enfoques modernos

Los modelos basados en cadenas de Markov y los enfoques modernos de procesamiento del lenguaje natural, como las redes neuronales recurrentes (RNN), las redes LSTM y los Transformers, utilizan diferentes mecanismos para procesar y generar texto.

| Criterio | Cadenas de Markov (n-gramas) | RNN / LSTM | Transformers |
|---|---|---|---|
| Contexto | Limitado a una cantidad fija de palabras anteriores. | Procesan secuencias y mantienen información mediante estados recurrentes. Las LSTM pueden conservar dependencias más largas. | Utilizan mecanismos de atención para relacionar diferentes partes de la secuencia. |
| Costo de entrenamiento | Bajo, principalmente basado en conteo de frecuencias. | Medio o alto, requiere entrenamiento de redes neuronales. | Alto, generalmente requiere grandes recursos computacionales. |
| Datos necesarios | Pueden funcionar con conjuntos de textos pequeños. | Necesitan más datos para aprender patrones lingüísticos. | Generalmente necesitan grandes cantidades de datos para obtener buenos resultados. |
| Interpretabilidad | Alta, permite consultar las probabilidades y frecuencias aprendidas. | Baja, debido a la complejidad de sus parámetros internos. | Baja, debido a la complejidad de sus mecanismos de atención y parámetros. |

En conclusión, las cadenas de Markov representan una alternativa sencilla y económica para la generación de texto, especialmente cuando se trabaja con recursos limitados. Sin embargo, los modelos neuronales modernos, particularmente los Transformers, ofrecen mejores capacidades para identificar relaciones entre palabras, mantener el contexto y producir textos más coherentes y complejos.

La elección del modelo depende del objetivo de la aplicación: Markov resulta conveniente para experimentos y sistemas simples, mientras que los enfoques modernos son más apropiados para aplicaciones avanzadas de procesamiento del lenguaje natural.
