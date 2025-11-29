# xtract

`xtract` es una herramienta en línea de comandos para extraer campos
específicos desde líneas de logs con formato `clave=valor`.\
Permite procesar tanto **archivos** como **STDIN**, incluyendo flujos
activos como `tail -f`.

Es ideal para pipelines, debugging, monitoreo y automatización.

## ✨ Características

-   Extrae cualquier campo informado por parámetro\

-   Procesa logs desde archivo (`-f`) o desde STDIN\

-   Funciona perfectamente con streaming, ej.:

        tail -f logs.txt | xtract ...

-   Reconoce valores entre comillas o sin comillas\

-   Salida normal (tabulada) o JSON línea por línea (`--json`)\

-   Opciones `--help` y `--version`\

-   Compatible con Python 3+

## 📦 Instalación

``` bash
chmod +x xtract.py
sudo ln xtract.py  /usr/local/bin/xtract
```

## 🚀 Uso

``` bash
xtract [opciones] campo1 campo2 campo3 ...
```

## Opciones

  -----------------------------------------------------------------------
  Opción                      Descripción
  --------------------------- -------------------------------------------
  `-f FILE`, `--file FILE`    Archivo a procesar. Si no se usa, lee desde
                              STDIN.

  `--json`                    Produce salida JSON por línea.

  `-v`, `--version`           Muestra la versión del programa.

  `--help`                    Muestra ayuda detallada.
  -----------------------------------------------------------------------

## 📘 Ejemplos

### Leer archivo

``` bash
xtract -f logs.txt container_name id time
```

### STDIN

``` bash
cat logs.txt | xtract id time status
```

### Streaming

``` bash
tail -f logs.txt | xtract --json id status
```

## 🧠 Formato aceptado

    clave=valor
    clave="valor con espacios"
    clave=valor_con_guiones
    clave=1234

## 📄 Licencia

MIT
