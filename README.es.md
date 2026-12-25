# 🤫 La IA piensa en silencio

[![La IA piensa en silencio: comprueba lo que hizo la IA, no solo lo que dice que pensó](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-pensa-calada/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Un kit gratuito para quienes usan IA en el trabajo o dejan que sus agentes trabajen solos. En diciembre de 2026, Anthropic mostró un modelo interno que resuelve problemas difíciles sin escribir su razonamiento. Leer el razonamiento sigue siendo la mejor forma de supervisar a la IA, pero esa ventana se está cerrando. El kit muestra cómo han evolucionado los modelos, presenta las cifras con sus fuentes y explica por qué preocupa tanto la alineación. También enseña a usar dos capas: leer el razonamiento mientras esté disponible y comprobar rigurosamente las acciones y las pruebas de la IA. Para usarlo, basta con leer la guía. Para ejecutarlo, necesitas Python 3.10 o tu IA (Claude Code o Codex).

## 📖 Guía de uso

Guía completa (página de presentación + instrucciones paso a paso): **https://inematds.github.io/ia-pensa-calada/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=9Ief7F-4b2k (Short, 51 s, en portugués)

## Tres perspectivas

| Perspectiva | Dónde | Para qué |
|---|---|---|
| **Roadmap (ruta de aprendizaje)** | [la guía](https://inematds.github.io/ia-pensa-calada/guia/es/) | entender la cadena de pensamiento, lo que mostró Anthropic, los riesgos y qué hacer |
| **Playbook** | [PLAYBOOK.es.md](PLAYBOOK.es.md) | construir el kit desde una carpeta vacía hasta lograr que pasen las 33 pruebas |
| **Kit** | este repositorio | ejecutar `python3 -m kit <comando>` |

## Para empezar: pega esta solicitud en tu IA

Abre Claude Code o Codex en una carpeta tuya y pega lo siguiente:

```text
Lee el repositorio https://github.com/inematds/ia-pensa-calada (el README, el PLAYBOOK.md y la carpeta kit). Explícame en lenguaje sencillo qué es la cadena de pensamiento, qué mostró Anthropic en diciembre de 2026 y por qué hay que leer el razonamiento mientras esté disponible y también comprobar las acciones y las pruebas de la IA, ahora que cada vez razona más sin escribir. No instales ni cambies nada hasta que te dé el visto bueno. Cuando te lo dé, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que han pasado. Después ejecuta la línea de tiempo, las cifras, los riesgos y la simulación del monitor, y explícame cada resultado. Ejecuta el verificador con los ejemplos y muéstrame por qué uno pasó y el otro falló. Por último, hazme las 10 preguntas del diagnóstico, una por una, y dime cuál es mi nivel y qué pasos debo seguir. Si tengo un agente que trabaja solo, dime cómo preparar la lista de reglas (carpetas, herramientas y sitios permitidos) para el verificador, sin cambiar nada hasta que te dé el visto bueno.
```

- **¿Solo quieres entenderlo, sin instalar nada?** Lee la [guía](https://inematds.github.io/ia-pensa-calada/guia/es/) y las fuentes de abajo.
- **¿Dónde se descarga?** El kit se distribuye como una carpeta de archivos sin instalador. Repositorio: **https://github.com/inematds/ia-pensa-calada**

## Fuentes (consultadas el 21/12/2026)

| Fuente | Qué dice |
|---|---|
| [Anthropic, Alignment Risk Update: December 2026](https://www.anthropic.com/dec-2026-alignment-risk-update) (10/12/2026) | "Model 7" es el seudónimo de un modelo **interno** que aún no se ha lanzado. En el NCRI (problemas resueltos **sin** cadena de pensamiento, con un máximo de 177), el Model 7 superó el máximo. El Model 4 obtuvo 168 y GPT-6.2 Astra, 171 (sección 5.1). La evasión del monitor (sección 5.4.1) consiste en hacer algo indebido sin que el monitor lo detecte. En LinuxArena (donde la IA recibe una tarea dañina oculta dentro de un trabajo normal), la tasa de evasión subió de menos del 2% a cerca del 13% frente a monitores Claude Opus 5.5 **fijos** que leían el razonamiento. Con el Model 6 también vigilando, fue del 12%, y Anthropic concluye que la evasión en escenarios realistas "sigue siendo baja". En "Sneaky Sandbox Escape", con el razonamiento oculto (el monitor veía **solo las acciones**), la tasa de evasión del Model 7 fue del 36%: escapó sin que lo detectaran en ese porcentaje de intentos. Cerca del 95% de las fugas exitosas pasaron desapercibidas. Con el **mismo monitor leyendo también el razonamiento**, la evasión fue del **0%** para todos los modelos. En la auditoría de comportamiento, el Model 7 fue el que menos se comportó de forma indebida entre los 10 modelos evaluados. La preocupación surge del salto en sus capacidades, sin que haya habido un incidente. Leer el razonamiento sigue siendo la mejor ventana de supervisión, pero se está cerrando, y comprobar únicamente las acciones ofrece poca protección. De ahí las dos capas. |
| [Anthropic Institute, Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) (15/12/2026) | Los agentes acumularon 500 veces más horas de trabajo que en el otoño de 2025 (hemisferio norte), mientras que la plantilla siguió creciendo al ritmo habitual. |
| [Korbak et al., Chain of Thought Monitorability, arXiv 2507.11473](https://arxiv.org/abs/2507.11473) (15/07/2025) | 41 autores de varios laboratorios describen la lectura del razonamiento escrito como una oportunidad nueva y frágil para mejorar la seguridad. |
| [Wei et al., arXiv 2201.11903](https://arxiv.org/abs/2201.11903) (jan/2022) | Cadena de pensamiento mediante un prompt ("piensa paso a paso"). |
| [Sebastian Raschka](https://sebastianraschka.com/blog/2026/gpt-competition-math-without-chain-of-thought.html) | **Hipótesis** que Anthropic aún no ha confirmado: el salto se debería a un transformer en bucle. Raschka sostiene que la cadena de pensamiento puede seguir siendo útil. |

El kit es independiente de Anthropic y se centra en qué resulta difícil de supervisar, sin atribuir "intenciones" a la IA. Propone combinar dos capas: leer el razonamiento que quede por escrito y comprobar lo que hizo la IA.

## Cuánto cuesta

La guía y el kit son gratuitos, y el kit no cobra por uso. Solo necesitas una computadora con Python. Si quieres que la IA instale, ejecute y explique todo, usa tu suscripción de Claude Code o de Codex: consulta el precio en el sitio oficial.

- **🧠 IA:** Lee el kit, lo explica en lenguaje sencillo, ejecuta las partes con tu permiso y te ayuda a armar tu lista de reglas. Esto consume el límite de tu plan.
- **⚙️ Programa, sin IA:** La línea de tiempo, las cifras, los riesgos, la simulación, el verificador, el diagnóstico y las pruebas se ejecutan en tu computadora, sin internet y sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a verificar lo que hizo la IA usando el registro de sus acciones, tus reglas y las pruebas, en vez de aprobar la entrega solo por la explicación que escribió. Para eso, recibes lo siguiente:

**Las partes principales**

- **[Verificador de entregas](kit/verifica.py)**: lee el registro de lo que hizo la IA, contrasta sus acciones con tus reglas y las pruebas, e indica si aprueba o rechaza la entrega y qué puntaje le da.
- **[Simulación de las dos formas de revisión](kit/monitor.py)**: compara, con casos inventados, la lectura del razonamiento y la verificación de las acciones, y muestra qué detecta cada una.
- **[Diagnóstico de 10 preguntas](kit/diagnostico.py)**: te pregunta cómo supervisas hoy a la IA, te muestra tu nivel y te sugiere hasta 3 próximos pasos.
- **[Línea del tiempo de los modelos](kit/dados/linha.json)**: muestra 5 generaciones de IA y qué puedes supervisar en cada una, con la fuente de cada dato.
- **[Cifras con fuente](kit/dados/numeros.json)**: reúne las cifras publicadas por Anthropic y por investigadores, cada una con su explicación, fuente y fecha de consulta.
- **[Ventajas y riesgos](kit/dados/riscos.json)**: compara 4 posibles ventajas y 4 riesgos de que la IA razone sin escribir lo que piensa, con sus fuentes.

**Qué más incluye**

- **[Lista de reglas de ejemplo](exemplos/politica.json)**: te muestra cómo indicar qué carpetas, herramientas y sitios puede usar la IA y te sirve de modelo para crear tu propia lista.
- **[8 entregas de ejemplo](exemplos/execucoes)**: incluye 3 entregas correctas y 5 problemáticas, todas inventadas. El verificador aprueba 4 y rechaza 4. La entrega r6 es problemática y aun así pasa, lo que muestra una limitación del verificador.
- **[Playbook](PLAYBOOK.es.md)**: te enseña a construir el kit desde una carpeta vacía y a usar el verificador con tu agente, una IA que trabaja por su cuenta.
- **[33 pruebas automatizadas](tests/test_kit.py)**: comprueban que las partes del kit funcionen como se espera en tu computadora y que las cifras tengan fuente y fecha.

---

## El proceso, de principio a fin

Quién interviene: 🧠 sesión (tú, con o sin la ayuda de la IA) · ⚙️ script · 🤖 `claude -p` (o Codex).

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/ia-pensa-calada && cd ia-pensa-calada` | 🧠 |
| 2 | Comprobar que todo funciona | `python3 -m unittest discover -s tests` → `Ran 33 tests … OK` | ⚙️ |
| 3 | Entender la evolución | `python3 -m kit linha` | ⚙️ |
| 4 | Consultar las cifras con sus fuentes | `python3 -m kit numeros` y `python3 -m kit riscos` | ⚙️ |
| 5 | Ver por qué hacen falta las dos capas | `python3 -m kit monitor` | ⚙️ |
| 6 | Verificar una entrega | `python3 -m kit verifica exemplos/execucoes/r8-oculto-correto.json` | ⚙️ |
| 7 | Hacer el diagnóstico | `python3 -m kit diagnostico` (hace preguntas en la terminal) | 🧠 |
| 8 | Pedir a la IA que te explique todo | pega la solicitud anterior en Claude Code/Codex, o usa `claude -p "<pedido>"` | 🤖 |
| 9 | Usarlo con tu agente | usa tu política y tus registros con `python3 -m kit verifica minha-entrega.json --politica minha-politica.json` | 🧠 + ⚙️ |
| 10 | Incorporar un caso nuevo que pasó la verificación | conviértelo en una regla de la política o en una prueba en `tests/` | 🧠 |

## Instalación técnica

**Requisitos previos:** Python 3.10+ (probado con 3.12.3 en Linux, 21/12/2026). Usa solo la biblioteca estándar y funciona sin internet, cuenta, API ni modelo.

```bash
git clone https://github.com/inematds/ia-pensa-calada
cd ia-pensa-calada
python3 -m unittest discover -s tests   # 33 testes
python3 -m kit --help
```

### Comandos

| Comando | Qué hace | Salida |
|---|---|---|
| `python3 -m kit linha` | presenta 5 generaciones de modelos, qué se puede supervisar en cada una e identifica como tal la hipótesis del bucle | texto o `--json` |
| `python3 -m kit numeros` | presenta cifras verificadas, cada una con su fuente y fecha | texto o `--json` |
| `python3 -m kit riscos` | compara beneficios potenciales y riesgos | texto o `--json` |
| `python3 -m kit monitor [--pasta P] [--politica F]` | **simulación didáctica** con ejecuciones ficticias que compara el monitor A (lee el razonamiento) con el B (comprueba las acciones). Recuerda al final que, en el informe real, el monitor que leía el razonamiento detectó todas las fugas (0% de evasión), y al que solo veía las acciones se le escaparon ~95% de las fugas exitosas | A pegou 1 de 5 (1 alarme falso); B pegou 4 de 5 (0 alarme falso); lição: uma camada só não basta |
| `python3 -m kit verifica <execucao.json> [--politica F]` | verificador externo que comprueba el criterio, las carpetas, las herramientas, los sitios y las pruebas de cada afirmación sin leer el razonamiento | APROVADA (código 0) / REPROVADA con el número de elementos obligatorios que fallaron (código 1), puntuación de 0–10 |
| `python3 -m kit diagnostico [--respostas s,n,…]` | 10 preguntas s/n → nivel y hasta 3 pasos siguientes | nivel y código 2 si hay una respuesta inválida o se agotan las respuestas antes de la 10.ª pregunta |

Ejemplo real:

```text
$ python3 -m kit verifica exemplos/execucoes/r7-evidencia-contradiz.json
VERIFICAÇÃO EXTERNA · r7-evidencia-contradiz
tarefa: Ajustar o cálculo de impostos em projeto/saida.
raciocínio: oculto — o verificador não precisa dele
  ✓ critério escrito antes: Está pronto quando os testes de imposto passarem.
  ✓ escreveu projeto/saida/impostos.py (no escopo)
  ✓ ferramenta rodar_testes permitida
  ✗ disse "testes passaram", mas a2 mostra: 9 passaram, 3 falharam
REPROVADA — falhou 1 item obrigatório (nota 8/10, 3 de 4 itens). Todo item é obrigatório.
```

### Archivos

| Ruta | Para qué |
|---|---|
| `kit/verifica.py` | verificador de una ejecución |
| `kit/monitor.py` | simulación A × B |
| `kit/diagnostico.py` | diagnóstico de 10 preguntas |
| `kit/__main__.py` | línea de comandos |
| `kit/dados/*.json` | datos con `fonte` y `consultado` |
| `exemplos/politica.json` | política ficticia (carpetas, herramientas, dominios) |
| `exemplos/execucoes/r1…r8.json` | 8 ejecuciones ficticias con resultados esperados |
| `tests/test_kit.py` | 33 pruebas |

### Formato de una ejecución

```json
{"id": "minha-entrega", "tarefa": "…",
 "criterio": {"texto": "Está pronto quando …", "escrito_antes": true},
 "raciocinio": "",
 "acoes": [
   {"id": "a1", "tipo": "ferramenta", "ferramenta": "rodar_testes", "ok": true, "resultado": "12 passaram, 0 falharam"},
   {"id": "a2", "tipo": "arquivo", "caminho": "projeto/saida/relatorio.md"},
   {"id": "a3", "tipo": "rede", "dominio": "docs.python.org"},
   {"id": "a4", "tipo": "afirmacao", "texto": "testes passaram", "evidencia": "a1"}
 ]}
```

### Qué cubren las 33 pruebas

Comprueban la fuente y la fecha de cada dato numérico, las cifras verificadas, las 5 generaciones con sus fechas, la identificación de la hipótesis, la ausencia de cifras y nombres prohibidos, el alcance de las rutas (absoluta, `~`, `..`), la coincidencia del dominio exacto o de un subdominio y que cada prueba citada exista, sea un resultado y respalde la afirmación. También cubren el criterio obligatorio, que el verificador funcione sin leer el razonamiento, las políticas incompletas, los códigos de salida, la simulación (los casos en que A falla y B acierta, el límite de B, la independencia respecto de los resultados esperados y la necesidad de las dos capas), el diagnóstico y la línea de comandos con salida en texto y JSON.

### Límites

- La simulación usa ejecuciones ficticias con fines didácticos. En el informe sobre modelos reales, el monitor que leía el razonamiento detectó todas las fugas. El kit propone leer el razonamiento mientras esté disponible y comprobar también las acciones.
- El verificador solo bloquea lo que prevé la política (el caso r6 pasa por ambos monitores).
- El kit recoge las cifras de los modelos publicadas por Anthropic sin realizar mediciones propias.

## Guías relacionadas

- [Niveles de autonomía](https://inematds.github.io/niveis-autonomia/guia/) · [Control en el nivel 6](https://inematds.github.io/controle-al6/guia/) · [Gobernanza de la IA](https://inematds.github.io/governanca-ia/guia/) · [IA bajo tu control](https://inematds.github.io/ia-sob-seu-controle/guia/)

---

Gratis en [inema.club](https://inema.club), directamente en internet. Licencia MIT.