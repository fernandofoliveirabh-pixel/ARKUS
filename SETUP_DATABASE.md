# 🔧 GUIA DE SETUP - ARKUS v2.0

## ⚡ OPÇÃO 1: Setup Rápido com SQLite (Recomendado para Testes)

Se você quer testar rapidamente sem instalar PostgreSQL:

### Passo 1: Modificar a configuração

Edite `src/core/config.py` e comente a configuração PostgreSQL, após adicione:

```python
# Para TESTES com SQLite
DATABASE_URL = "sqlite:///./arkus_test.db"
```

### Passo 2: Instalar dependências
```bash
cd c:\Users\nando\Downloads\arkus_refactored_completo\Arkus
pip install -r requirements.txt
```

### Passo 3: Criar as tabelas
```bash
python -c "from src.database.models import Base, engine; Base.metadata.create_all(engine); print('✅ Tabelas criadas!')"
```

### Passo 4: Iniciar o servidor
```bash
python -m uvicorn src.api.main:app --reload
```

### Passo 5: Acessar a API
- Swagger: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc
- Health check: http://localhost:8000/api/health

---

## 🛢️ OPÇÃO 2: Setup Completo com PostgreSQL (Produção)

### Passo 1: Instalar PostgreSQL

**Windows:**
```bash
# Baixar de: https://www.postgresql.org/download/windows/
# Ou usar chocolatey:
choco install postgresql
```

**WSL/Linux:**
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
```

### Passo 2: Criar banco de dados e usuário

```sql
-- Abra o psql e execute:

-- Criar usuário
CREATE USER arkus_user WITH PASSWORD 'sua_senha_segura';

-- Criar banco de dados
CREATE DATABASE arkus_db OWNER arkus_user;

-- Conceder permissões
GRANT ALL PRIVILEGES ON DATABASE arkus_db TO arkus_user;
\c arkus_db
GRANT ALL PRIVILEGES ON SCHEMA public TO arkus_user;
```

### Passo 3: Atualizar .env

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=arkus_db
DB_USER=arkus_user
DB_PASSWORD=sua_senha_segura
```

### Passo 4: Instalar dependências
```bash
pip install -r requirements.txt
```

### Passo 5: Criar as tabelas
```bash
python -c "from src.database.models import Base, engine; Base.metadata.create_all(engine); print('✅ Tabelas criadas!')"
```

### Passo 6: Executar migrations (se houver)
```bash
# Executar SQL manual
psql -U arkus_user -d arkus_db -f migrations/0001_initial_schema.sql
psql -U arkus_user -d arkus_db -f migrations/0002_add_financial_tables.sql
```

### Passo 7: Iniciar o servidor
```bash
python -m uvicorn src.api.main:app --reload
```

---

## 🧪 Testar a Conexão

### Teste 1: Health Check
```bash
curl http://localhost:8000/api/health
```

Resposta esperada:
```json
{"status": "ok", "version": "2.0.0", "environment": "development"}
```

### Teste 2: Registrar usuário
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "teste@exemplo.com",
    "nome": "Teste",
    "password": "SenhaSegura@123",
    "password_confirm": "SenhaSegura@123"
  }'
```

### Teste 3: Fazer login
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "teste@exemplo.com",
    "password": "SenhaSegura@123"
  }'
```

---

## ❌ Solução de Problemas

### Erro: "Module not found"
```bash
pip install -r requirements.txt
```

### Erro: "Connection refused" (PostgreSQL)
- Verifique se PostgreSQL está rodando: `pg_isready`
- Verifique as credenciais no `.env`
- Teste a conexão: `psql -U arkus_user -h localhost -d arkus_db`

### Erro: "Database does not exist"
- Execute os passos de criação do banco acima

### Erro: "table already exists"
- Delete o arquivo `arkus_test.db` (SQLite) ou execute:
```bash
psql -U arkus_user -d arkus_db -c "DROP SCHEMA public CASCADE; CREATE SCHEMA public;"
```

---

## 🚀 Próximos Passos Após Conectar

1. Abra http://localhost:8000/api/docs (Swagger)
2. Clique em "Authorize" para login
3. Registre um usuário
4. Teste os endpoints de CRUD
5. Execute os testes: `pytest tests/test_crud_endpoints.py -v`

---

## 📞 Precisa de Ajuda?

Qual erro específico você está recebendo? Compartilhe:
- Mensagem de erro exata
- Qual banco você pretende usar (SQLite ou PostgreSQL)
- Se conseguiu instalar as dependências

Estou aqui para ajudar! 🎯
