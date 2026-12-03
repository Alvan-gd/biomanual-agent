"""Interfaz de línea de comandos (CLI) para biomanual-agent."""

import argparse
import sys
from src.agent import run_agent, AgentResponse


def main() -> None:
    """Punto de entrada principal para la interfaz CLI de biomanual-agent."""
    parser = argparse.ArgumentParser(
        description="Asistente técnico CLI para soporte de Ingeniería Biomédica (BioVital M-400)."
    )
    parser.add_argument(
        "--manual",
        type=str,
        default="data/monitor_multiparametro_v1.md",
        help="Ruta al archivo Markdown del manual técnico."
    )
    parser.add_argument(
        "--query",
        type=str,
        required=True,
        help="Consulta técnica en lenguaje natural."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Imprime el objeto AgentResponse crudo en formato JSON."
    )

    args = parser.parse_args()

    try:
        response = run_agent(query=args.query, manual_path=args.manual)

        if args.json:
            print(response.model_dump_json(indent=2))
            sys.exit(0)

        if response.bloqueado_por_seguridad:
            print(f"[BLOQUEADO POR SEGURIDAD] {response.respuesta}")
            sys.exit(2)

        print(response.respuesta)
        if response.citas_fuente:
            print(f"\nCitas fuente: {', '.join(response.citas_fuente)}")
        if response.codigo_error_consultado:
            print(f"Código de error consultado: {response.codigo_error_consultado}")
        sys.exit(0)

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error inesperado: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
