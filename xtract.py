#!/usr/bin/env python3
import sys
import json
import argparse
import re

VERSION = "2.1"

# -------------------------------
# Parseador de una línea
# -------------------------------
def parse_line(line):
    regex = re.compile(r'(\w+)=(?:"([^"]*)"|([^,\s]+))')
    results = {}
    for key, v1, v2 in regex.findall(line):
        results[key] = v1 if v1 else v2
    return results


# -------------------------------
# Procesar stream (archivo o STDIN)
# -------------------------------
def process_stream(stream, fields, json_output=False):
    for line in stream:
        parsed = parse_line(line)
        data = {f: parsed.get(f, "") for f in fields}

        if json_output:
            print(json.dumps(data, ensure_ascii=False), flush=True)
        else:
            # salida tipo columnas
            row = "\t".join(data[f] for f in fields)
            print(row, flush=True)


# -------------------------------
# Main
# -------------------------------
def main():
    parser = argparse.ArgumentParser(
        description=(
            "Parsea logs en formato clave=valor y extrae campos específicos.\n"
            "Funciona con archivo o STDIN (compatible con 'tail -f')."
        ),
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        "-f", "--file",
        help="Archivo a procesar. Si se omite, lee desde STDIN."
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Salida en formato JSON por línea."
    )

    parser.add_argument(
        "-v", "--version",
        action="store_true",
        help="Muestra la versión del programa."
    )

    parser.add_argument(
        "fields",
        nargs="*",
        help="Campos a extraer del log."
    )

    args = parser.parse_args()

    if args.version:
        print(f"logparser.py versión {VERSION}")
        sys.exit(0)

    if not args.fields:
        print("Error: Debe informar al menos un campo.\n")
        parser.print_help()
        sys.exit(1)

    # Archivo o STDIN
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                process_stream(f, args.fields, json_output=args.json)
        except Exception as e:
            print(f"Error abriendo archivo: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        process_stream(sys.stdin, args.fields, json_output=args.json)


if __name__ == "__main__":
    main()
