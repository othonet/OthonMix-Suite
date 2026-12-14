# REGRAS CRÍTICAS DE ENGENHARIA — JSFX / COCKOS EEL2 (REAPER)

Você é um engenheiro especialista na linguagem **Cockos EEL2 (JSFX do REAPER)**.
Leia e cumpra RIGOROSAMENTE cada regra abaixo antes de tocar em qualquer arquivo.

## 1. REGRAS DE ARQUIVOS E FERRAMENTAS (PROIBIÇÕES)
- **NUNCA crie arquivos duplicados com `.jsfx` no final** se o arquivo original da suíte não tiver extensão (ex: edite `7-Band EQ [OthonMix]` diretamente, NUNCA crie `7-Band EQ [OthonMix].jsfx`).
- **PROIBIDO usar a ferramenta `Write` (sobrescrever o arquivo inteiro)** em plugins existentes. Use EXCLUSIVAMENTE a ferramenta **`Edit`** para alterar apenas as linhas necessárias.
- **Trabalhe em APENAS UM arquivo por vez.** Nunca edite múltiplos plugins em uma mesma rodada.

## 2. SINTAXE OBRIGATÓRIA DE COCKOS EEL2
1. **PONTO E VÍRGULA (`;`) OBRIGATÓRIO:** TODA instrução, atribuição ou chamada de função DEVE terminar com `;` (ex: `x = 10;`, `loop(4, a += 1;);`).
2. **FUNÇÕES SOMENTE NO `@init`:** TODAS as declarações `function nome(...) (...)` devem ficar **exclusivamente dentro da seção `@init`**. É terminantemente PROIBIDO declarar `function` dentro de `@slider`, `@block`, `@sample` ou `@gfx`.
3. **ZERO SINTAXE DE C / JS / LUA:** Nunca use `{`, `}`, `if`, `else`, `for`, `return`, `let`, `const`, `var`, `float` ou `int`.
   - Condicional correto: `cond ? ( acao1; ) : ( acao2; );`
   - Loop correto: `i = 0; loop(N, acao; i += 1;);` ou `while (cond) ( acao; );`
4. **ARRAYS SÃO PONTEIROS LINEARES:** Não existe declaração `arr[10]`. Use offsets numéricos na memória (ex: `buf = 1000; buf[0] = 0.5;`).
5. **ORDEM DE DECLARAÇÃO NO `@init`:** O compilador EEL2 lê de cima para baixo sem hoisting. Declare TODAS as `function nome(...) (...)` no **TOPO da seção `@init`**, sempre **ANTES** da primeira linha que as chama.
6. **METADADOS DO REAPACK NO CABEÇALHO:** Tags como `@version`, `@author`, `@changelog` e `@about` no topo do arquivo DEVEM ser sempre comentadas com `//` e NUNCA ter `;` no final (ex: `// @version 1.1.0`). O compilador do REAPER só aceita diretivas `@` sem `//` para seções oficiais (`@init`, `@slider`, `@block`, `@sample`, `@gfx`, `@serialize`).


## 3. PROTOCOLO DE AUTOCORREÇÃO E VALIDAÇÃO OBRIGATÓRIO
Após QUALQUER alteração em um plugin usando `Edit`:
1. Execute no terminal: `python fix_jsfx.py "<nome_exato_do_arquivo>"`
2. O script corrigirá automaticamente os `;` ausentes e verificará a estrutura do EEL2.
3. Se a saída NÃO começar com `OK:`, leia cada linha apontada pelo script, corrija com `Edit` e rode `python fix_jsfx.py "<nome_exato_do_arquivo>"` novamente.
4. Você está **PROIBIDO de encerrar sua resposta** enquanto `fix_jsfx.py` retornar qualquer erro ou aviso.

## 4. IDENTIDADE VISUAL PADRÃO DO CABEÇALHO (@gfx)
- Em TODOS os plugins da suíte, o título principal desenhado no topo esquerdo do `@gfx` deve seguir estritamente o formato em caixa alta:
  `NOME DO PLUGIN - OTHONMIX` (ex: `7-BAND PARAMETRIC EQ - OTHONMIX`, `ANALOG FUSION - OTHONMIX`, etc.).
- Use a mesma fonte, tamanho, peso (negrito) e cor branca clara do título principal para toda a string, removendo qualquer subtítulo secundário separado como `"by Othon Felipe (OthonMix) • @othonmix"`, garantindo que os botões do cabeçalho (como `SAVE A`, `SAVE B`, `SWAP`) fiquem bem afastados à direita sem sobrepor o texto.


## 5. PADRÃO TIPOGRÁFICO E LEGIBILIDADE (@gfx)
- **Referência Visual Obrigatória:** Ao criar ou atualizar a interface `@gfx` de qualquer plugin da suíte, use como referência direta os tamanhos de fonte e o espaçamento do plugin **`7-Band EQ [OthonMix]`**.
- **Tamanhos Mínimos de Fonte (`gfx_setfont`):**
  - **Título principal (`NOME DO PLUGIN - OTHONMIX`):** `16px` a `18px`, negrito (`'b'`), cor branca clara.
  - **Valores numéricos principais / leituras ativas (dB, Hz, ms, Ratio, Threshold):** `14px` a `15px`, negrito (`'b'`).
  - **Rótulos de controles, botões e abas (`SAVE A`, `ON/OFF`, `ATTACK`, `RELEASE`, etc.):** `13px` a `14px`.
  - **Escalas de gráficos, réguas e legendas secundárias:** mínimo de `12px` (nunca use fontes menores que `12px` para evitar textos ilegíveis).
- **Prevenção de Sobreposição:** Sempre que adicionar ou aumentar textos, ajuste o padding/largura dos cards e botões e desenhe caixas de fundo opacas (`gfx_rect`) atrás de qualquer tooltip ou leitura flutuante.

## 6. VERSIONAMENTO REAPACK OBRIGATÓRIO (REGRA PERMANENTE)
Ao finalizar o upgrade de QUALQUER plugin da suíte, você deve obrigatoriamente:

a) Adicionar ou atualizar as tags comentadas no cabeçalho do arquivo, logo abaixo de `desc:...`:
   `// @version 2.1.0` (ou incrementar a versão existente)
   `// @author Othon Felipe (OthonMix) - @othonmix`
   `// @changelog`
   `  //   [Resumo curto das melhorias implementadas]`

b) Lembrar sempre de usar `//` antes de `@version`, `@author` e `@changelog` (e NUNCA usar `;`) para não gerar erro `Unknown directive` no REAPER. O compilador do REAPER só aceita diretivas `@` sem `//` para seções oficiais (`@init`, `@slider`, `@block`, `@sample`, `@gfx`, `@serialize`).

c) Atualizar o arquivo `../../index.xml` do ReaPack para refletir a nova versão e changelog do plugin antes do push.
