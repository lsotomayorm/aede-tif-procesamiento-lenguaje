<!-- Dueño: Integrante 4.
CONTRATO:
- [ ] Vocabulario V como espacio de estados (ver README: V incluye </s>, no <s>).
- [ ] Tokens <s> y </s> y reglas de tokenización (las de modelo.normalizar / modelo.tokenizar).
- [ ] P(wi|wi-1) = C(wi-1,wi) / C(wi-1) por conteo (MLE).
- [ ] Suavizado de Laplace: (C(wi-1,wi)+1) / (C(wi-1)+|V|), y por qué evita ceros.
- [ ] Supuestos del modelo.
CÓDIGO: src/markov_nlp/modelo.py
Imágenes: docs/img/04-*.png
-->
# 4. Modelamiento matemático (bigramas)

## 4.1 Del texto al espacio de estados

## 4.2 Tokenización y marcadores <s>, </s>

## 4.3 Probabilidad condicional por conteo

## 4.4 Suavizado de Laplace

## 4.5 Supuestos del modelo
