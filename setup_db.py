#!/usr/bin/env python
"""
Script de setup automático - Arkus v2.0
Cria banco de dados SQLite e tabelas automaticamente
"""

import sys
import os
from pathlib import Path

# Setup path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def setup_database():
    """Configura o banco de dados automaticamente"""
    print("=" * 60)
    print("🔧 SETUP AUTOMÁTICO - ARKUS v2.0")
    print("=" * 60)
    
    try:
        # 1. Verificar dependências
        print("\n1️⃣  Verificando dependências...")
        try:
            import fastapi
            import sqlalchemy
            import pydantic
            print("   ✅ Dependências OK")
        except ImportError as e:
            print(f"   ❌ Erro: {e}")
            print("\n   Execute: pip install -r requirements.txt")
            return False
        
        # 2. Criar banco SQLite
        print("\n2️⃣  Criando banco de dados SQLite...")
        from src.database.models import Base, engine
        
        try:
            Base.metadata.create_all(engine)
            print("   ✅ Tabelas criadas com sucesso!")
        except Exception as e:
            print(f"   ❌ Erro ao criar tabelas: {e}")
            return False
        
        # 3. Testar conexão
        print("\n3️⃣  Testando conexão...")
        try:
            from sqlalchemy import text
            with engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                print("   ✅ Conexão OK")
        except Exception as e:
            print(f"   ❌ Erro na conexão: {e}")
            return False
        
        # 4. Informações finais
        print("\n" + "=" * 60)
        print("✅ SETUP CONCLUÍDO COM SUCESSO!")
        print("=" * 60)
        print("\n📍 Próximos passos:")
        print("   1. python -m uvicorn src.api.main:app --reload")
        print("   2. Abra: http://localhost:8000/api/docs")
        print("   3. Registre um usuário e teste!")
        print("\n💡 Ou execute os testes:")
        print("   pytest tests/test_crud_endpoints.py -v")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ Erro durante setup: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = setup_database()
    sys.exit(0 if success else 1)
