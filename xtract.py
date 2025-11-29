#!/usr/bin/env python3
import sys
import re
import json


def parse_line(line):
    """
    Parsea una sola línea de log y devuelve un dict con key=value.
    """
    results = {}
    regex = re.compile(r'(\w+)=(?:"([^"]*)"|([^,\s]+))')
    for key, v1, v2 in regex.findall(line):
        value = v1 if v1 else v2
        results[key] = value
    return results


def print_table(fields, parsed_lines):
    """
    Imprime salida en formato tabla alineada con espacios.
    """
    table = [fields]

    for parsed in parsed_lines:
        row = [parsed.get(f, "") for f in fields]
        table.append(row)

    col_widths = [
        max(len(str(row[i])) for row in table)
        for i in range(len(fields))
    ]

    for row in table:
        print("   ".join(str(row[i]).ljust(col_widths[i]) for i in range(len(fields))))


def print_json(fields, parsed_lines):
    """
    Imprime salida JSON.
    """
    output = []
    for parsed in parsed_lines:
        output.append({f: parsed.get(f, "") for f in fields})
    print(json.dumps(output, indent=2))


def load_lines_from_input(filename):
    """
    Si filename es None → leer STDIN.
    Si filename existe → leer archivo.
    """
    if filename is None:
        # Leer STDIN completo
        return sys.stdin.read().splitlines()
    else:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read().splitlines()


def main():
    if len(sys.argv) < 2:
        print("Uso:")
        print("  parse_buffer.py archivo.log campo1 campo2 ...")
        print("  parse_buffer.py --json archivo.log campo1 campo2 ...")
        print("  cat archivo.log | parse_buffer.py campo1 campo2 ...")
        print("  cat archivo.log | parse_buffer.py --json campo1 campo2 ...")
        sys.exit(1)

    use_json = False
    filename = None

    args = sys.argv[1:]

    # Detectar --json
    if args[0] == "--json":
        use_json = True
        args = args[1:]

    # ¿Primer argumento es un archivo?
    if len(args) > 1 and not args[0].startswith("-"):
        try:
            open(args[0]).close()
            filename = args[0]
            fields = args[1:]
        except:
            filename = None
            fields = args
    else:
        filename = None
        fields = args

    # Cargar líneas (archivo o stdin)
    try:
        lines = load_lines_from_input(filename)
    except Exception as e:
        print(f"Error al leer entrada: {e}")
        sys.exit(1)

    parsed_lines = [parse_line(line) for line in lines]

    if use_json:
        print_json(fields, parsed_lines)
    else:
        print_table(fields, parsed_lines)


if __name__ == "__main__":
    main()

