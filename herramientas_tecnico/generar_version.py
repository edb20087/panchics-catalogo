"""Genera version.json a partir del productos.xlsx actual.

Uso:
    python generar_version.py                        # versión automática (timestamp)
    python generar_version.py "Subí precios de mayo" # con nota
"""
from __future__ import annotations

import sys
import json
import hashlib
import datetime
from pathlib import Path

HERE = Path(__file__).parent


def sha256_short(ruta: Path) -> str:
    h = hashlib.sha256()
    h.update(ruta.read_bytes())
    return h.hexdigest()[:16]


def siguiente_version(actual: str) -> str:
    """1.0 → 1.1, 1.9 → 1.10, etc."""
    try:
        partes = actual.split('.')
        partes[-1] = str(int(partes[-1]) + 1)
        return '.'.join(partes)
    except Exception:
        return datetime.datetime.now().strftime('%Y%m%d.%H%M')


def main():
    xlsx = HERE / 'productos.xlsx'
    if not xlsx.exists():
        print(f'ERROR: no se encontró {xlsx}')
        print('Copiá productos.xlsx en la misma carpeta que este script.')
        input('\nPresioná Enter para cerrar...')
        sys.exit(1)

    version_json = HERE / 'version.json'
    if version_json.exists():
        try:
            datos = json.loads(version_json.read_text(encoding='utf-8'))
            version_actual = datos.get('version', '1.0')
        except Exception:
            version_actual = '1.0'
    else:
        version_actual = '1.0'

    version_nueva = siguiente_version(version_actual)
    fecha = datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
    nota = sys.argv[1] if len(sys.argv) > 1 else ''
    hash_xlsx = sha256_short(xlsx)

    datos = {
        'version': version_nueva,
        'fecha': fecha,
        'nota': nota,
        'hash': hash_xlsx,
    }
    version_json.write_text(
        json.dumps(datos, ensure_ascii=False, indent=2),
        encoding='utf-8')

    print(f'version.json generado:')
    print(f'  Versión : {version_actual} → {version_nueva}')
    print(f'  Fecha   : {fecha}')
    print(f'  Hash    : {hash_xlsx}')
    if nota:
        print(f'  Nota    : {nota}')
    print()


if __name__ == '__main__':
    main()
