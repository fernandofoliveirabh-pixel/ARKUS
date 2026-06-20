# Arkus v2.0 - Setup Rápido

## ⚡ 3 Passos para Começar

### 1️⃣ Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2️⃣ Configurar Banco de Dados
```bash
# Opção A: Automático (Recomendado)
python setup_db.py

# Opção B: Manual com SQLite
python -c "from src.database.models import Base, engine; Base.metadata.create_all(engine); print('✅ OK')"
```

### 3️⃣ Iniciar Servidor
```bash
python -m uvicorn src.api.main:app --reload
```

---

## 🎯 Pronto!

✅ Acesse: **http://localhost:8000/api/docs**

---

## 🪟 Windows - Opção Rápida

```bash
# Execute no PowerShell:
python setup_db.py
python -m uvicorn src.api.main:app --reload
```

Ou clique em: **start.bat**

---

## 📦 Dependências Necessárias

- Python 3.9+
- FastAPI 0.104+
- SQLAlchemy 2.0+
- PostgreSQL ou SQLite

---

## ✅ Testar Endpoints

Swagger: http://localhost:8000/api/docs  
ReDoc: http://localhost:8000/api/redoc

---

## 🧪 Executar Testes

```bash
pytest tests/test_crud_endpoints.py -v
```

---

**Precisa de ajuda?** Veja: `SETUP_DATABASE.md`
