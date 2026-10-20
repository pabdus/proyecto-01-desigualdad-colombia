# Desigualdad Regional en Colombia: Análisis de Brechas en Educación, Vivienda y Servicios Básicos

> En los cinco departamentos analizados, el **14.9% de las personas de 15 años o más en zona rural no sabe leer ni escribir, frente al 2.3% en las cabeceras: 6.6 veces más**. Solo el 28.5% de las viviendas en Chocó tienen acueducto, frente al 99.5% en Bogotá.

---

## Problema de negocio

Las cifras nacionales promedian realidades radicalmente distintas: en el censo de 2018, la cobertura de acueducto va del 99.5% de las viviendas en Bogotá al 28.5% en Chocó.

**¿Qué tan grandes son las brechas entre departamentos colombianos en educación, vivienda y acceso a servicios básicos?** Y más importante: **¿cómo se manifiestan entre zonas urbanas y rurales dentro de cada departamento?**

Este análisis es relevante para tomadores de decisiones en política pública, organismos de cooperación internacional y ONGs que necesitan datos granulares para focalizar inversión social.

---

## Datos

| Fuente | Descripción | Tamaño |
|--------|-------------|--------|
| [DANE — Censo Nacional de Población y Vivienda 2018](https://microdatos.dane.gov.co/index.php/catalog/643) | Microdatos de viviendas, hogares y personas | 15.4M personas y 5.6M registros de vivienda (5 departamentos) |

**Departamentos seleccionados:** Bogotá (referencia urbana), Antioquia (grande y diverso), Caldas (eje cafetero, punto medio), La Guajira (rural, fronterizo, indígena) y Chocó (mayor pobreza nacional, mayoría afrodescendiente). Los resultados describen estos cinco departamentos, no el país.

**Zonas:** urbano = cabecera municipal; rural = centros poblados y rural disperso (clasificación del DANE).

---

## Metodología

El análisis combina estadística descriptiva, pruebas de hipótesis e inferencia para cuantificar las brechas.

**Carga y procesamiento:** la tabla de personas de los cinco departamentos ocupa unos 2.3 GB en memoria aun con solo 11 columnas. Se cargó un departamento a la vez y solo con las columnas necesarias.

**Definiciones:** todas las categorías siguen el [diccionario oficial del DANE](https://microdatos.dane.gov.co/index.php/catalog/643/data-dictionary). El analfabetismo se mide en personas de 15 años o más, sin contar a quienes no informaron. La educación superior agrupa técnica profesional o tecnológica, universitaria y posgrado, en personas de 25 años o más. La cobertura de servicios se calcula sobre las viviendas ocupadas con personas presentes, que son las únicas con esos datos.

**Pruebas de hipótesis:** prueba Z de proporciones, Chi-cuadrado de independencia y regresión logística para la brecha de alfabetismo urbano-rural. Con millones de registros cualquier diferencia resulta significativa (p < 0.001), así que lo informativo es el tamaño del efecto: la diferencia en puntos porcentuales, el cociente de tasas y el odds ratio.

**Reproducibilidad:** `scripts/recalculo.py` recalcula desde los microdatos todas las cifras de este README; su salida está en [`reports/recalculo.md`](reports/recalculo.md).

---

## Resultados

### Cobertura de servicios básicos: dos Colombias

![Cobertura de servicios por departamento](reports/figures/01_cobertura_servicios.png)

Bogotá supera el 94% en los cinco servicios públicos domiciliarios (energía, acueducto, alcantarillado, gas y recolección de basuras); en internet llega al 75.5%. Chocó tiene un rezago severo: 28.5% de acueducto, 20.4% de alcantarillado y 2.4% de gas natural. En La Guajira, la energía eléctrica llega solo al 60.7% de las viviendas, la más baja de los cinco.

| Servicio | Bogotá | Antioquia | Caldas | La Guajira | Chocó |
|----------|--------|-----------|--------|------------|-------|
| Energía eléctrica | 99.8% | 98.8% | 98.7% | 60.7% | 75.8% |
| Acueducto | 99.5% | 90.1% | 88.8% | 46.6% | 28.5% |
| Alcantarillado | 99.2% | 82.6% | 81.2% | 41.9% | 20.4% |
| Gas natural | 94.3% | 62.2% | 63.2% | 40.4% | 2.4% |
| Internet | 75.5% | 52.5% | 43.0% | 10.8% | 14.0% |

*La tabla excluye a quienes no informaron; la figura los incluye en el denominador, por eso el gas de Bogotá aparece allí en 93.1%.*

### Alfabetismo: la zona rural como factor de exclusión

| Personas de 15 años o más | Urbano | Rural |
|---------------------------|--------|-------|
| No saben leer ni escribir | 2.3% | 14.9% |

La tasa rural es **6.6 veces la urbana** (12.6 puntos porcentuales de diferencia). Expresado como odds ratio, las odds de no saber leer ni escribir son 7.55 veces mayores en zona rural (IC 95%: 7.50–7.59). Es una comparación cruda: no ajusta por edad, sexo ni departamento.

### Educación superior: brechas uniformes y profundas

| Departamento | Urbano | Rural | Brecha |
|-------------|--------|-------|--------|
| Bogotá | 42.1% | 16.3% | 25.8 pp |
| Chocó | 29.0% | 5.3% | 23.7 pp |
| Caldas | 26.8% | 4.9% | 21.9 pp |
| La Guajira | 28.7% | 6.9% | 21.8 pp |
| Antioquia | 29.6% | 8.1% | 21.5 pp |

Porcentaje de personas de 25 años o más con educación superior. La brecha urbano-rural va de 21.5 a 25.8 puntos porcentuales en todos los departamentos. Caldas rural tiene solo 4.9%, frente al 42.1% de Bogotá urbano. La zona rural de Bogotá es pequeña (unas 8,400 personas de 25 años o más), así que su cifra es la menos estable.

*La figura de esta sección todavía muestra la decodificación anterior (ver Correcciones).*

![Brecha educativa urbano vs rural](reports/figures/02_brecha_educativa_urbano_rural.png)

### Mapa coroplético: cobertura de acueducto

![Mapa de Colombia — cobertura de acueducto](reports/figures/03_mapa_coropletico_acueducto.png)

---

## Correcciones (octubre de 2026)

Una revisión de las cifras contra el diccionario oficial del DANE encontró errores en la versión original del análisis. El notebook conserva el análisis original; las cifras de este README salen de `scripts/recalculo.py`.

- **Nivel educativo:** el notebook decodificaba mal `P_NIVEL_ANOSR` (por ejemplo, tomaba el código 9, que es posgrado, por «ninguno»). Eso cambiaba la tabla de educación superior y llevó a describir el código 9 como una anomalía del eCenso, cuando es el perfil esperable del posgrado.
- **Analfabetismo:** la versión anterior citaba un odds ratio de 5.39 como «veces más probabilidad», que no es lo mismo. Además, las tasas contaban «no informa» como analfabeta y el odds ratio lo contaba como alfabeta. Ahora se usa una sola definición (15 años o más, sin «no informa») y se da el cociente de tasas junto al odds ratio.
- **Tamaños:** el total es de 15.4M personas (antes se redondeaba a 15.3M), y los registros de vivienda son 5.6M (antes se citaban 4.5M, una cifra sin respaldo).
- **Fuentes:** se retiró el Banco Mundial, que se citaba como fuente pero no se usó.

---

## Instalación y uso

```bash
git clone https://github.com/pabdus/proyecto-01-desigualdad-colombia.git
cd proyecto-01-desigualdad-colombia

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac

pip install -r requirements.txt
```

**Datos:** descargar los microdatos del DANE para los departamentos 05 (Antioquia), 11 (Bogotá), 17 (Caldas), 27 (Chocó) y 44 (La Guajira) desde [microdatos.dane.gov.co](https://microdatos.dane.gov.co/index.php/catalog/643/get_microdata). Requiere registro gratuito. Descomprimir los archivos `_CSV.zip` de cada departamento en `Data/<código><Departamento>/` (por ejemplo, `Data/27Choco/`).

```bash
python scripts/recalculo.py --data Data   # cifras del README (solo biblioteca estándar)
jupyter notebook notebooks/01-eda.ipynb   # análisis original
```

---

## Trabajo futuro

- Extender el análisis a los 33 departamentos para un mapa coroplético completo con datos reales en todas las regiones.
- Incorporar datos de la GEIH (Gran Encuesta Integrada de Hogares) para cruzar con indicadores de ingreso y empleo.
- Ajustar la brecha de alfabetismo por edad, sexo y departamento con una regresión logística multivariable.
- Construir un índice compuesto de desigualdad departamental que combine educación, servicios y calidad de vivienda en una sola métrica.

---

## Estructura del proyecto

```
proyecto-01-desigualdad-colombia/
├── README.md
├── requirements.txt
├── Data/                       ← no incluido en el repo
│   ├── 05Antioquia/ … 44LaGuajira/   ← microdatos DANE por departamento
│   └── processed/              ← indicadores calculados
├── notebooks/
│   └── 01-eda.ipynb            ← análisis original
├── scripts/
│   └── recalculo.py            ← cifras del README desde los microdatos
├── reports/
│   ├── recalculo.md            ← salida de scripts/recalculo.py
│   └── figures/                ← visualizaciones
└── .gitignore
```

---

## Autor

**Pablo Alberto Duque Marín**
- Pregrado en Ciencia de Datos — Universidad Compensar (en curso)
- Maestría en Estadística Aplicada — Universidad Cuauhtémoc, México (en curso)
- Máster Universitario en Inteligencia Artificial — UNIR, España (en curso); TFM sobre detección de fallos industriales (proceso Tennessee Eastman)
- Portafolio: [pabloduque.dev](https://pabloduque.dev)

---

*Proyecto 01 del [portafolio](https://pabloduque.dev) — abril de 2026*
