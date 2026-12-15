import sys
import re

RESERVED_FUNCS = {
    'sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2', 'sqr', 'sqrt', 'pow', 'exp', 'log', 'log10',
    'abs', 'min', 'max', 'sign', 'floor', 'ceil', 'invsqrt', 'rand', 'time', 'time_precise', 'memcpy',
    'memset', 'freembuf', 'stack_push', 'stack_pop', 'stack_peek', 'stack_exch', 'loop', 'while',
    'slider', 'sliderchange', 'slider_automate', 'slider_show', 'spl', 'mdct', 'imdct', 'fft', 'ifft',
    'fft_real', 'ifft_real', 'fft_permute', 'fft_ipermute', 'convolve_c', 'gfx_lineto', 'gfx_line',
    'gfx_rect', 'gfx_rectto', 'gfx_setpixel', 'gfx_getpixel', 'gfx_drawnumber', 'gfx_drawchar',
    'gfx_drawstr', 'gfx_measurestr', 'gfx_printf', 'gfx_setfont', 'gfx_getfont', 'gfx_showmenu',
    'gfx_setcursor', 'gfx_blit', 'gfx_blitext', 'gfx_blurto', 'gfx_gradrect', 'gfx_muladdrect',
    'gfx_deltablit', 'gfx_transformblit', 'gfx_circle', 'gfx_roundrect', 'gfx_arc', 'gfx_triangle',
    'gfx_set', 'gfx_evalrect', 'gfx_getimgdim', 'gfx_loadimg', 'gfx_setimgdim', 'file_open',
    'file_close', 'file_rewind', 'file_var', 'file_mem', 'file_avail', 'file_riff', 'file_text',
    'file_string', 'midisend', 'midirecv', 'midisyx', 'strcmp', 'stricmp', 'strncmp', 'strnicmp',
    'strcpy', 'strcat', 'strlen', 'sprintf', 'match', 'matchi',
    'local'
}

def auto_fix_and_check(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"ERRO: Arquivo não encontrado -> '{filepath}'")
        sys.exit(1)

    fixed_lines = []
    errors = []
    section = "HEADER"
    paren_balance = 0
    in_block_comment = False
    declared_funcs = set()
    func_calls_in_init = []
    pending_func_empty = None  # (linha, nome, secao) da function declarada esperando corpo

    for idx, raw_line in enumerate(lines, 1):
        stripped = raw_line.strip()
        indent = raw_line[:len(raw_line) - len(raw_line.lstrip())]

        comment_part = ""
        code_part = stripped
        if '//' in stripped and not in_block_comment:
            parts = stripped.split('//', 1)
            code_part = parts[0].strip()
            comment_part = " //" + parts[1]

        if in_block_comment:
            if '*/' in code_part:
                in_block_comment = False
            fixed_lines.append(raw_line)
            continue
        if '/*' in code_part and '*/' not in code_part:
            in_block_comment = True
            fixed_lines.append(raw_line)
            continue

        if not code_part:
            fixed_lines.append(raw_line)
            continue

        # Verifica função com corpo vazio declarada na linha anterior
        if pending_func_empty is not None:
            p_idx, p_fname, p_sec = pending_func_empty
            pending_func_empty = None
            if code_part.strip() == ');':
                errors.append(f"Linha {p_idx} ({p_sec}): Função '{p_fname}' com corpo vazio 'function ... ();' proibida em EEL2 (fecha na linha {idx}).")

        if code_part.startswith('@'):
            if paren_balance != 0:
                errors.append(f"Linha {idx}: Parênteses desbalanceados antes de '{code_part}' (saldo: {paren_balance})")
                paren_balance = 0
            section = code_part.split()[0]
            fixed_lines.append(raw_line)
            continue

        if section == "HEADER":
            fixed_lines.append(raw_line)
            continue

        if '{' in code_part or '}' in code_part:
            errors.append(f"Linha {idx} ({section}): Uso proibido de '{{' ou '}}' em EEL2.")
        if re.search(r'\b(if|else|for|return|let|const|var|float|int|void)\b', code_part):
            errors.append(f"Linha {idx} ({section}): Palavra-chave inválida em EEL2 -> '{code_part}'")

        # Detecta concatenação de strings com '+' (proibido em EEL2)
        if section in ('@init', '@gfx', '@slider', '@sample'):
            if re.search(r'"[^"]*"\s*\+\s*', code_part) or re.search(r'\+\s*"[^"]*"', code_part):
                errors.append(f"Linha {idx} ({section}): Concatenação de string com '+' proibida em EEL2. Use sprintf(#tmp, ...) antes de gfx_drawstr -> '{code_part}'")

        # Detecta declaração de função
        func_decl = re.match(r'^function\s+([a-zA-Z0-9_.]+)\s*\(', code_part)
        if func_decl:
            fname = func_decl.group(1)
            if section != '@init':
                errors.append(f"Linha {idx} ({section}): Função '{fname}' declarada fora de @init.")
            else:
                # Verifica se a própria função chama algo ainda não declarado
                body_calls = re.findall(r'\b([a-zA-Z_][a-zA-Z0-9_.]*)\s*\(', code_part[func_decl.end():])
                for c in body_calls:
                    if c not in RESERVED_FUNCS and c != fname and c not in declared_funcs:
                        func_calls_in_init.append((idx, c, section, f"dentro de function {fname}"))
                declared_funcs.add(fname)
                # Detecta função com corpo vazio na mesma linha ou marca para verificar próxima linha
                rest_same_line = code_part[func_decl.end():].strip()
                if rest_same_line == ');' or rest_same_line == ')':
                    errors.append(f"Linha {idx} ({section}): Função '{fname}' com corpo vazio proibida em EEL2.")
                else:
                    pending_func_empty = (idx, fname, section)
        elif section in ('@init', '@gfx'):
            # Verifica chamadas de função no @init/@gfx fora da linha de declaração
            calls = re.findall(r'\b([a-zA-Z_][a-zA-Z0-9_.]*)\s*\(', code_part)
            for c in calls:
                if c not in RESERVED_FUNCS and c not in declared_funcs:
                    func_calls_in_init.append((idx, c, section, code_part))

        line_delta = code_part.count('(') - code_part.count(')')
        paren_balance += line_delta

        if not code_part.endswith((';', '(', '?', ':', '+', '-', '*', '/', ',', '&', '|', '=')):
            if paren_balance == 0 and not code_part.startswith('function '):
                code_part = code_part + ";"

        fixed_lines.append(f"{indent}{code_part}{comment_part}\n")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.writelines(fixed_lines)

    # Valida se alguma função chamada no @init/@gfx foi declarada DEPOIS da chamada
    for call_line, fname, sec, context in func_calls_in_init:
        if fname in declared_funcs:
            errors.append(f"Linha {call_line} ({sec}): Função '{fname}' chamada ANTES de ser declarada! Mova 'function {fname}(...)' para ACIMA da linha {call_line}.")

    # Valida se alguma função chamada no @init/@gfx NUNCA foi declarada em lugar algum do arquivo
    for call_line, fname, sec, context in func_calls_in_init:
        if fname not in declared_funcs:
            errors.append(f"Linha {call_line} ({sec}): Função '{fname}' chamada mas NUNCA declarada no arquivo! Declare 'function {fname}(...)' no topo do @init.")

    if paren_balance != 0:
        errors.append(f"Final do arquivo: Parênteses não fechados corretamente (saldo final: {paren_balance}).")

    if errors:
        print(f"ERROS RESTANTES EM '{filepath}' (corrija com Edit):")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    else:
        print(f"OK: '{filepath}' autocorrigido e validado com sucesso!")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python fix_jsfx.py \"nome_do_plugin\"")
        sys.exit(1)
    auto_fix_and_check(sys.argv[1])
