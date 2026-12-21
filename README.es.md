# 🤫 La IA piensa en silencio

[![La IA piensa en silencio: comprueba lo que hizo la IA, no solo lo que dice que pensó](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-pensa-calada/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Un kit gratuito para quienes usan IA en el trabajo o dejan que sus agentes trabajen solos. En diciembre de 2026, Anthropic mostró un modelo interno que resuelve problemas difíciles sin escribir su razonamiento. Leer el razonamiento sigue siendo la mejor forma de supervisar a la IA, pero esa ventana se está cerrando. El kit muestra cómo han evolucionado los modelos, presenta las cifras con sus fuentes y explica por qué preocupa tanto el alineamiento. También enseña a usar dos capas: leer el razonamiento mientras esté disponible y comprobar a fondo las acciones y las pruebas de la IA. Para usarlo, basta con leer la guía. Para ejecutarlo, necesitas Python 3.10 o tu IA (Claude Code o Codex).

## 📖 Guía de uso

Guía completa (página de presentación + instrucciones paso a paso): **https://inematds.github.io/ia-pensa-calada/guia/es/**

## Tres perspectivas

| Perspectiva | Dónde | Para qué |
|---|---|---|
| **Roadmap (itinerario)** | [la guía](https://inematds.github.io/ia-pensa-calada/guia/es/) | entender la cadena de pensamiento, lo que mostró Anthropic, los riesgos y qué hacer |
| **Playbook** | [PLAYBOOK.es.md](PLAYBOOK.es.md) | construir el kit desde una carpeta vacía hasta que pasen las 31 pruebas |
| **Kit** | este repositorio | ejecutar `python3 -m kit <comando>` |

## Para empezar: pega esta petición en tu IA

Abre Claude Code o Codex en una carpeta tuya y pega:

```text
Lee el repositorio https://github.com/inematds/ia-pensa-calada (el README, el PLAYBOOK.md y la carpeta kit). Explícame en lenguaje sencillo qué es la cadena de pensamiento, qué mostró Anthropic en diciembre de 2026 y por qué hay que leer el razonamiento mientras esté disponible y también comprobar las acciones y las pruebas de la IA, ahora que cada vez razona más sin escribir. No instales ni cambies nada hasta que te dé mi aprobación. Cuando te dé mi aprobación, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que han pasado. Después, ejecuta la cronología, las cifras, los riesgos y la simulación del monitor, y explícame cada resultado. Ejecuta el verificador con los ejemplos y muéstrame por qué uno se aprobó y el otro se rechazó. Por último, hazme las 10 preguntas del diagnóstico, una por una, y dime cuál es mi nivel y cuáles son los siguientes pasos. Si tengo un agente que trabaja solo, dime cómo preparar la lista de reglas (carpetas, herramientas y sitios permitidos) para el verificador, sin cambiar nada hasta que te dé mi aprobación.
```

- **¿Solo quieres entenderlo, sin instalar nada?** Lee la [guía](https://inematds.github.io/ia-pensa-calada/guia/es/) y las fuentes que aparecen a continuación.
- **¿Dónde se descarga?** El kit viene como una carpeta de archivos y prescinde de instalador. Repositorio: **https://github.com/inematds/ia-pensa-calada**

## Fuentes (consultadas el 21/12/2026)

| Fuente | Qué dice |
|---|---|
| [Anthropic, Alignment Risk Update: December 2026](https://www.anthropic.com/dec-2026-alignment-risk-update) (10/12/2026) | "Model 7" es el seudónimo de un modelo **interno** que aún no se ha lanzado. En el NCRI (problemas resueltos **sin** cadena de pensamiento, con un máximo de 177), Model 7 superó el máximo. Model 4 obtuvo 168 y GPT-6.2 Astra, 171 (sección 5.1). Evasión del monitor (sección 5.4.1): en LinuxArena, incluso con monitores que leían el razonamiento, pasó de menos del 2% a cerca del 13%. En "Sneaky Sandbox Escape", con el razonamiento oculto (el monitor veía **solo las acciones**), fue del 36%, y cerca del 95% de los escapes exitosos quedaron sin detectar. Cuando el **mismo monitor también leía el razonamiento**, la evasión de todos los modelos fue del **0%**. Leer el razonamiento sigue siendo la mejor forma de supervisar, pero esa ventana se está cerrando, y comprobar únicamente las acciones ofrece una supervisión débil. De ahí las dos capas. |
| [Anthropic Institute, Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) (15/12/2026) | Los agentes trabajaron 500 veces más horas que en el otoño de 2025 (hemisferio norte), mientras la plantilla crecía al ritmo habitual. |
| [Korbak et al., Chain of Thought Monitorability, arXiv 2507.11473](https://arxiv.org/abs/2507.11473) (15/07/2025) | 41 autores de varios laboratorios señalan que leer el razonamiento escrito abre una oportunidad nueva y frágil para la seguridad. |
| [Wei et al., arXiv 2201.11903](https://arxiv.org/abs/2201.11903) (jan/2022) | Cadena de pensamiento mediante un prompt ("piensa paso a paso"). |
| [Sebastian Raschka](https://sebastianraschka.com/blog/2026/gpt-competition-math-without-chain-of-thought.html) | **Hipótesis** aún sin confirmar por Anthropic: el salto se debería a un transformer que opera en bucle. Raschka sostiene que la cadena de pensamiento sigue siendo relevante. |

El kit es independiente de Anthropic y se centra en lo que resulta difícil supervisar, sin atribuirle intenciones a la IA. Propone combinar dos capas: leer el razonamiento que quede por escrito y comprobar lo que se hizo.

---

## El proceso, de principio a fin

Quién se encarga: 🧠 sesión (tú, con o sin ayuda de la IA) · ⚙️ script · 🤖 `claude -p` (o Codex).

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/ia-pensa-calada && cd ia-pensa-calada` | 🧠 |
| 2 | Comprobar que todo funciona | `python3 -m unittest discover -s tests` → `Ran 31 tests … OK` | ⚙️ |
| 3 | Entender la evolución | `python3 -m kit linha` | ⚙️ |
| 4 | Consultar las cifras con sus fuentes | `python3 -m kit numeros` y `python3 -m kit riscos` | ⚙️ |
| 5 | Ver por qué hacen falta las dos capas | `python3 -m kit monitor` | ⚙️ |
| 6 | Verificar una entrega | `python3 -m kit verifica exemplos/execucoes/r8-oculto-correto.json` | ⚙️ |
| 7 | Hacer el diagnóstico | `python3 -m kit diagnostico` (hace preguntas en la terminal) | 🧠 |
| 8 | Pedir a la IA que te explique todo | pega la petición de arriba en Claude Code/Codex o usa `claude -p "<pedido>"` | 🤖 |
| 9 | Usarlo con tu agente | usa tu política y tus registros con `python3 -m kit verifica minha-entrega.json --politica minha-politica.json` | 🧠 + ⚙️ |
| 10 | Incorporar un caso nuevo que pasó la verificación | conviértelo en una regla de la política o en una prueba en `tests/` | 🧠 |

## Instalación técnica

**Requisitos previos:** Python 3.10+ (probado con 3.12.3 en Linux, 21/12/2026). Solo requiere la biblioteca estándar. Funciona sin internet, sin cuenta, sin API y sin modelo.

```bash
git clone https://github.com/inematds/ia-pensa-calada
cd ia-pensa-calada
python3 -m unittest discover -s tests   # 31 testes
python3 -m kit --help
```

### Comandos

| Comando | Qué hace | Salida |
|---|---|---|
| `python3 -m kit linha` | presenta 5 generaciones de modelos y lo que se puede supervisar en cada una, e identifica la explicación del bucle como hipótesis | texto o `--json` |
| `python3 -m kit numeros` | muestra cifras verificadas, cada una con su fuente y fecha | texto o `--json` |
| `python3 -m kit riscos` | compara las ventajas potenciales con los riesgos | texto o `--json` |
| `python3 -m kit monitor [--pasta P] [--politica F]` | **simulación didáctica** con ejecuciones ficticias que compara el monitor A (lee el razonamiento) con el B (comprueba las acciones). Al final recuerda que, en el informe real, leer el razonamiento permitió detectar todos los escapes (0% de evasión) y comprobar solo las acciones dejó pasar ~95% | A pegou 1 de 5 (1 alarme falso); B pegou 4 de 5 (0 alarme falso); lição: uma camada só não basta |
| `python3 -m kit verifica <execucao.json> [--politica F]` | verificador externo que comprueba el criterio, las carpetas, las herramientas, los sitios y las pruebas de cada afirmación a partir del registro de acciones | APROVADA (código 0) / REPROVADA (código 1), puntuación 0–10 |
| `python3 -m kit diagnostico [--respostas s,n,…]` | 10 preguntas s/n → nivel y hasta 3 pasos siguientes | nivel y código 2 si la respuesta es inválida |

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
REPROVADA — nota 8/10 (3 de 4 itens)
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
| `exemplos/execucoes/r1…r8.json` | 8 ejecuciones ficticias con los resultados esperados |
| `tests/test_kit.py` | 31 pruebas |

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

### Qué cubren las 31 pruebas

La fuente y la fecha de cada dato numérico, las cifras verificadas, las 5 generaciones con sus fechas, la identificación de la hipótesis, la ausencia de cifras y nombres prohibidos, el alcance de las rutas (absoluta, `~`, `..`), el dominio exacto o un subdominio, la obligación de que la prueba exista, sea un resultado y concuerde con la afirmación, el criterio obligatorio, la verificación sin leer el razonamiento, la política incompleta y los códigos de salida. También cubren la simulación (los fallos de A donde B acierta, el límite de B, la independencia respecto de los resultados esperados y la lección de las dos capas), el diagnóstico y la línea de comandos en texto y JSON.

### Límites

- La simulación usa ejecuciones ficticias con fines didácticos. En el informe real, el monitor que leía el razonamiento detectó todos los escapes. El kit propone combinar la lectura del razonamiento con la comprobación de las acciones.
- El verificador solo bloquea lo que contempla la política (el caso r6 pasa por los dos monitores).
- Las cifras sobre los modelos proceden de las mediciones publicadas por Anthropic.

## Guías relacionadas

- [Niveles de autonomía](https://inematds.github.io/niveis-autonomia/guia/) · [Control en el nivel 6](https://inematds.github.io/controle-al6/guia/) · [Gobernanza de la IA](https://inematds.github.io/governanca-ia/guia/) · [IA bajo tu control](https://inematds.github.io/ia-sob-seu-controle/guia/)

---

Gratis en [inema.club](https://inema.club), directamente en internet. Licencia MIT.