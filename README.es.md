# 🤫 IA pensa calada

[![IA pensa calada: comprueba lo que hizo la IA, no lo que dice que pensó](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-pensa-calada/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Un kit gratuito para quienes usan IA en el trabajo o dejan que sus agentes trabajen solos. En diciembre de 2026, Anthropic mostró un modelo interno que resuelve problemas difíciles sin escribir su razonamiento. Esto hace que leer lo que la IA «pensó» ya no baste para supervisarla. El kit muestra cómo han evolucionado los modelos, de dónde salen las cifras y por qué el alineamiento preocupa a todo el mundo. También enseña a comprobar las acciones de la IA y las pruebas que aporta. Para empezar, basta con leer la guía. Para ejecutar el kit, usa Python 3.10 o tu IA (Claude Code o Codex).

## 📖 Guía de uso

Guía completa (página de presentación + instrucciones paso a paso): **https://inematds.github.io/ia-pensa-calada/guia/es/**

## Tres perspectivas

| Perspectiva | Dónde | Para qué |
|---|---|---|
| **Roadmap (itinerario)** | [la guía](https://inematds.github.io/ia-pensa-calada/guia/es/) | entender la cadena de pensamiento, qué mostró Anthropic, cuáles son los riesgos y qué hacer |
| **Playbook** | [PLAYBOOK.es.md](PLAYBOOK.es.md) | construir el kit desde una carpeta vacía hasta que pasen las 30 pruebas |
| **Kit** | este repositorio | ejecutar el kit con `python3 -m kit <comando>` |

## Para empezar: pega esta petición en tu IA

Abre Claude Code o Codex en una carpeta tuya y pega lo siguiente:

```text
Lee el repositorio https://github.com/inematds/ia-pensa-calada (el README, el PLAYBOOK.md y la carpeta kit). Explícame con palabras sencillas qué es la cadena de pensamiento, qué mostró Anthropic en diciembre de 2026 y por qué comprobar las acciones de la IA es más importante cuando razona sin escribir. No instales ni cambies nada hasta que te dé permiso. Cuando te lo dé, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Después, ejecuta los comandos de la cronología, las cifras, los riesgos y la simulación del monitor, y explícame cada resultado. Ejecuta el verificador con los ejemplos y muéstrame por qué uno fue aprobado y el otro rechazado. Por último, hazme las 10 preguntas del diagnóstico, una por una, y dime cuál es mi nivel y qué pasos seguir. Si tengo un agente que trabaja solo, dime cómo preparar la lista de reglas para el verificador (carpetas, herramientas y sitios permitidos), sin cambiar nada hasta que te dé permiso.
```

- **¿Solo quieres entenderlo, sin instalar nada?** Lee la [guía](https://inematds.github.io/ia-pensa-calada/guia/es/) y las fuentes de abajo.
- **¿Dónde se descarga?** El kit viene en una carpeta de archivos y se puede usar sin instalador. Repositorio: **https://github.com/inematds/ia-pensa-calada**

## Fuentes (consultadas el 21/12/2026)

| Fuente | Qué dice |
|---|---|
| [Anthropic, Alignment Risk Update: December 2026](https://www.anthropic.com/dec-2026-alignment-risk-update) (10/12/2026) | "Model 7" es el seudónimo de un modelo **interno** que sigue sin publicarse. En NCRI (problemas resueltos **sin** cadena de pensamiento, con un tope de 177), Model 7 superó el tope. Model 4 obtuvo 168 y GPT-6.2 Astra, 171 (sección 5.1). La evasión del monitor pasó de menos del 2% a cerca del 13% con la cadena de pensamiento visible. Con el razonamiento oculto, alcanzó el 36% en la prueba "Sneaky Sandbox Escape", y cerca del 95% de los escapes exitosos pasaron inadvertidos (sección 5.4). |
| [Anthropic Institute, Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) (15/12/2026) | Las horas de trabajo de los agentes se multiplicaron por 500 desde el otoño de 2025 (hemisferio norte), mientras la plantilla crecía al ritmo habitual. |
| [Korbak et al., Chain of Thought Monitorability, arXiv 2507.11473](https://arxiv.org/abs/2507.11473) (15/07/2025) | Según 41 autores de varios laboratorios, leer el razonamiento escrito ofrece una oportunidad nueva y frágil para mejorar la seguridad. |
| [Wei et al., arXiv 2201.11903](https://arxiv.org/abs/2201.11903) (jan/2022) | Cadena de pensamiento inducida con un prompt («piensa paso a paso»). |
| [Sebastian Raschka](https://sebastianraschka.com/blog/2026/gpt-competition-math-without-chain-of-thought.html) | **Hipótesis** pendiente de confirmación por Anthropic. El salto se debería a un transformer en bucle. Raschka considera que la cadena de pensamiento sigue siendo relevante. |

El kit es independiente de Anthropic. Se centra en lo que resulta difícil de supervisar y en cómo comprobar lo que hizo la IA, sin atribuirle «intenciones».

---

## El proceso, de principio a fin

Quién lo hace: 🧠 sesión (tú, con o sin ayuda de la IA) · ⚙️ script · 🤖 `claude -p` (o Codex).

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/ia-pensa-calada && cd ia-pensa-calada` | 🧠 |
| 2 | Comprobar que todo funciona | `python3 -m unittest discover -s tests` → `Ran 30 tests … OK` | ⚙️ |
| 3 | Entender la evolución | `python3 -m kit linha` | ⚙️ |
| 4 | Consultar las cifras y sus fuentes | `python3 -m kit numeros` y `python3 -m kit riscos` | ⚙️ |
| 5 | Comparar la lectura del razonamiento con la comprobación de las acciones | `python3 -m kit monitor` | ⚙️ |
| 6 | Verificar una entrega | `python3 -m kit verifica exemplos/execucoes/r8-oculto-correto.json` | ⚙️ |
| 7 | Hacer el diagnóstico | `python3 -m kit diagnostico` (hace las preguntas en la terminal) | 🧠 |
| 8 | Pedirle a la IA que te explique todo | pega la petición de arriba en Claude Code/Codex o usa `claude -p "<pedido>"` | 🤖 |
| 9 | Usar el kit con tu agente | aplica tu política a tus registros con `python3 -m kit verifica minha-entrega.json --politica minha-politica.json` | 🧠 + ⚙️ |
| 10 | Incorporar un caso nuevo que pasó la verificación | conviértelo en una regla de la política o en una prueba en `tests/` | 🧠 |

## Instalación técnica

**Requisitos previos:** Python 3.10+ (probado con 3.12.3 en Linux, 21/12/2026). Solo usa la biblioteca estándar. Funciona sin internet, sin cuenta, sin API y sin modelo.

```bash
git clone https://github.com/inematds/ia-pensa-calada
cd ia-pensa-calada
python3 -m unittest discover -s tests   # 30 pruebas
python3 -m kit --help
```

### Comandos

| Comando | Qué hace | Salida |
|---|---|---|
| `python3 -m kit linha` | presenta 5 generaciones de modelos, explica qué se puede supervisar en cada una e identifica la hipótesis del bucle | texto o `--json` |
| `python3 -m kit numeros` | muestra cifras verificadas, cada una con su fuente y fecha | texto o `--json` |
| `python3 -m kit riscos` | compara las ventajas potenciales con los riesgos | texto o `--json` |
| `python3 -m kit monitor [--pasta P] [--politica F]` | **simulación didáctica** con ejecuciones ficticias que compara el monitor A (lee el razonamiento) con el B (comprueba las acciones) | A pegou 1 de 5 (1 alarme falso); B pegou 4 de 5 (0 alarme falso) |
| `python3 -m kit verifica <execucao.json> [--politica F]` | verificador externo que comprueba el criterio, las carpetas, las herramientas, los sitios y la evidencia de cada afirmación sin leer el razonamiento | APROVADA (código 0) / REPROVADA (código 1), nota 0–10 |
| `python3 -m kit diagnostico [--respostas s,n,…]` | 10 preguntas s/n → nivel y hasta 3 pasos siguientes | nivel o código 2 si la respuesta no es válida |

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
| `tests/test_kit.py` | 30 pruebas |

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

### Qué cubren las 30 pruebas

La fuente y la fecha de cada elemento con una cifra, las cifras verificadas, las 5 generaciones con fechas, la identificación de la hipótesis y la ausencia de cifras y nombres prohibidos. También cubren el alcance de las rutas (absolutas, `~`, `..`), la coincidencia exacta de dominios y la aceptación de subdominios. Comprueban que la evidencia exista, que sea un resultado y que respalde la afirmación, que el criterio sea obligatorio, que el verificador funcione sin leer el razonamiento, cómo se trata una política incompleta y qué códigos de salida se devuelven. Por último, cubren la simulación (dónde falla A y acierta B, cuál es el límite de B y que los resultados esperados no influyan), el diagnóstico y la salida de la línea de comandos en texto y JSON.

### Límites

- La simulación usa ejecuciones ficticias con fines didácticos. Queda fuera de su alcance medir modelos reales.
- El verificador solo bloquea lo que contempla la política (el caso r6 pasa por ambos monitores).
- Las cifras de los modelos proceden de publicaciones de Anthropic. El kit se limita a presentarlas.

## Guías relacionadas

- [Niveles de autonomía](https://inematds.github.io/niveis-autonomia/guia/) · [Control en el nivel 6](https://inematds.github.io/controle-al6/guia/) · [Gobernanza de la IA](https://inematds.github.io/governanca-ia/guia/) · [IA bajo tu control](https://inematds.github.io/ia-sob-seu-controle/guia/)

---

Gratis en [inema.club](https://inema.club), directamente en internet. Licencia MIT.