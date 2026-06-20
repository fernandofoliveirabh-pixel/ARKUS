from pathlib import Path
import sys

# Permitir imports dos pacotes dentro de src
sys.path.insert(0, str(Path(__file__).parent / "src"))

from database.models import DatabaseConnection
from core.logger import app_logger


def main() -> None:
    print("Iniciando Arkus...")

    db = DatabaseConnection()
    db.create_tables()

    app_logger.info("Banco de dados Arkus inicializado.")
    print("Arkus inicializado. Crie o arquivo .env e execute 'python scripts/migrate_sqlite_to_postgres.py <sqlite_db>' para migrar dados.")


if __name__ == "__main__":
    main()
