"""
generate_audit_report.py
=========================
Generuje raport audytu wyprowadzeń Spin(10) ToE w formacie Markdown.

Użycie:
    python scripts/generate_audit_report.py

    lub z wyjściem do pliku:
    python scripts/generate_audit_report.py --output docs/DERIVATION-AUDIT.md

Cel: rekomendacja Priorytet 1 z docs/RECENZJA-NAUKOWA.md
— automatyczny audyt co jest wyprowadzone (DERIVED), a co jest fit (FIT).
"""

import sys
import os
import argparse
from pathlib import Path

# Dodaj src/ do ścieżki
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from derivation_registry import DerivationRegistry, generate_audit_markdown
from formulas_catalog import register_all_formulas


def main():
    parser = argparse.ArgumentParser(
        description="Generuje raport audytu wyprowadzeń Spin(10) ToE"
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        default=None,
        help="Ścieżka do pliku wyjściowego (domyślnie: wypisz na stdout)"
    )
    parser.add_argument(
        "--no-register",
        action="store_true",
        help="Pomiń auto-rejestrację (np. jeśli już zarejestrowano)"
    )
    args = parser.parse_args()

    if not args.no_register:
        # Rejestruj wszystkie formuły
        registry = register_all_formulas()
    else:
        registry = DerivationRegistry.instance()

    # Generuj raport
    report = generate_audit_markdown(registry)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report, encoding='utf-8')
        print(f"Raport zapisany do: {args.output}")
        print(f"Zarejestrowanych formuł: {len(registry.all_formulas())}")
    else:
        print(report)


if __name__ == "__main__":
    main()
