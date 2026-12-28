# El número de Ramsey de libros R(B_64, B_65) es 259

**Juan Luis Linares O.** · 19 de diciembre de 2026 · Nota breve y certificado · Licencia: CC BY 4.0 · Versión en español del 28 de diciembre de 2026

Este paquete contiene una coloración explícita en rojo y azul del grafo completo con 258 vértices en la que por cada arista roja pasan
a lo sumo 63 triángulos rojos y por cada arista azul pasan a lo sumo 64 triángulos azules. No tiene B_64 rojo ni B_65 azul (B_k = k
triángulos que comparten una arista), de modo que R(B_64, B_65) >= 259. La nota `Ramsey259_es.pdf` también demuestra, mediante un recuento de triángulos
y un argumento de paridad, la cota superior R(B_64, B_65) <= 259, debida a Rousseau y Sheehan (1978). Por lo tanto, **R(B_64, B_65) = 259**.

Esto resuelve el caso n = 65 de la pregunta de si R(B_(n-1), B_n) = 4n - 1 para todo n. Ese caso figura como abierto en el
apéndice A de Chung y Wesley, arXiv:2610.36522v1 (octubre de 2026); 129 = 3 x 43 no es potencia de un primo, así que las familias
algebraicas conocidas no se aplican. Una búsqueda en arXiv, Zenodo y OpenAlex el 19 de diciembre de 2026 no encontró ninguna afirmación anterior de este resultado.

## Comprobar el testigo

Python 3, sin paquetes de terceros, alrededor de un segundo:

```
python3 verify.py
```

`verify.py` construye el grafo a partir de los dos conjuntos de `witness.json`, cuenta los vecinos comunes del mismo color de cada uno de los
33 153 pares de vértices y, por separado, decodifica `red_graph.g6` y comprueba que es el mismo grafo. Resultado esperado:

| Color | Aristas | Grado de cada vértice | Mayor libro |
|---|---:|---:|---:|
| Rojo | 16 512 | 128 | B_63 |
| Azul | 16 641 | 129 | B_64 |

Otras comprobaciones independientes: `second_checker_bitmask.py` (un segundo programa con aritmética de máscaras de bits, escrito por separado;
muestra sus mensajes en español) da los mismos números; el archivo graph6 también se leyó con NetworkX; y todos los triángulos se recontaron
con un programa en S1N-PROG compilado a C. Al cambiar un elemento de B, los verificadores fallan.
La nota reduce toda la verificación a 64 desigualdades enteras que se pueden comprobar a mano (sección 3).

## Construcción

Los vértices son pares (s, x) con s en {0, 1} y x en Z_129; número de vértice = 129*s + x. Aristas rojas: dentro del bloque 0, cuando la
diferencia está en A; dentro del bloque 1, cuando la diferencia no nula no está en A; entre (0, x) y (1, y), cuando y - x está en B.
Todos los demás pares son azules. A es simétrico y tiene 64 elementos; B tiene 64 elementos. Los dos conjuntos están en `witness.json` y en la nota.

## Archivos

- `Ramsey259_es.pdf`, `Ramsey259_es.tex` — la nota en español (compilar dos veces con pdfLaTeX).
- `Ramsey259.pdf`, `main.tex` — la misma nota en inglés. `README.md` — esta página en inglés.
- `witness.json` — m, A, B y la regla de construcción. `red_graph.g6` — el grafo rojo en formato graph6.
- `verify.py` — verificador. `second_checker_bitmask.py` — segundo verificador, independiente.
- `MANIFEST.sha256` — sumas de control (`shasum -a 256 -c MANIFEST.sha256`).

## Cómo se halló, y herramientas

El testigo proviene de una búsqueda heurística; su validez descansa solo en las comprobaciones anteriores.

- **S1N** (Sistema Uno Numérico) es el sistema de programas del propio autor; su lenguaje S1N-PROG trabaja con valores ternarios
  balanceados (-1, 0, +1). Aún no es público. S1N generó los conjuntos candidatos A (una búsqueda tabú sobre conjuntos simétricos de 64 elementos),
  los clasificó con un puntaje basado en Fourier que estima cuántos B admisibles existen (el conjunto usado quedó en primer lugar), calculó
  los pesos por distancia del costo de la búsqueda, recontó los triángulos del testigo e hizo la búsqueda bibliográfica.
- La búsqueda de B corrió en un motor tabú en CUDA sobre una NVIDIA L4 (en cada paso se intercambia un elemento de B, 20 000 pasos por
  descenso), con un costo que premia la holgura en distancias escogidas. Los pesos figuran en la nota. Con pesos de
  intensidad creciente, la frecuencia con que la búsqueda alcanzó un exceso bajo fue entre 3 y 4,5 veces la observada sin ellos. El testigo apareció tras
  2 893 968 descensos (78 minutos), el 2026-12-19 a las 03:39:19 UTC, la hora registrada por el proyecto.

## Declaración sobre inteligencia artificial

El autor dirigió el trabajo y asume la responsabilidad del resultado. Claude (Anthropic) ayudó con la función de costo de la búsqueda
y con la verificación; Gemini (Google), con el motor en GPU, la corrida y el certificado original; OpenAI Codex, con comprobaciones
independientes, el argumento de la cota superior y la redacción. El certificado se puede comprobar sin confiar en ninguna de estas herramientas.

## Referencias

- C. C. Rousseau y J. Sheehan, On Ramsey numbers for books, J. Graph Theory 2 (1978), 77-87.
- W. J. Wesley, Lower bounds for book Ramsey numbers, Discrete Math.; arXiv:2410.03625.
- S. Chung y W. J. Wesley, Constructions for nearly diagonal book Ramsey numbers, arXiv:2610.36522v1 (2026).
