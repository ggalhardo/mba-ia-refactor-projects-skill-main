================================
ARCHITECTURE AUDIT REPORT
================================
Project: task-manager-api
Stack:   Python + Flask-SQLAlchemy + SQLite
Files:   10 analyzed | ~700 lines of code

## Summary
CRITICAL: 2 | HIGH: 4 | MEDIUM: 3 | LOW: 3

## Findings

### [CRITICAL] Secret Key Hardcoded & Debug Mode Enabled
File: app.py:12
Description: `SECRET_KEY` hardcoded (`'super-secret-key-123'`) e `debug=True` ativado por padrão.
Impact: Exposição de chaves de sessão e vulnerabilidade de debug em ambiente produtivo.
Recommendation: Carregar via variáveis de ambiente com `os.environ.get()`.

### [CRITICAL] SQL Injection / Vulnerable Raw Queries (se aplicável) ou Falta de Sanitização
File: routes/task_routes.py:30-45
Description: Embora utilize SQLAlchemy, há construção manual de filtros complexos e manipulação de tags via string split insegura (`t.tags.split(',')`).
Impact: Potencial corrupção de dados e tratamento inadequado de coleções.
Recommendation: Normalizar relacionamento de tags com tabela dedicada de tags (M:N).

### [HIGH] Lógica de Negócio Acoplada nas Rotas (Blueprints)
File: routes/task_routes.py:15-80
Description: A rota `/tasks` (GET) contém lógicas complexas de cálculo de atraso (`overdue`), formatação de dicionários e consultas encadeadas a usuários e categorias diretamente no endpoint.
Impact: Violação do princípio de separação de responsabilidades do MVC.
Recommendation: Extrair a lógica de negócio e transformação para Services ou métodos do Model.

### [HIGH] Tratamento de Erros Silencioso (Except Vazio)
File: routes/task_routes.py:65 (`except: return jsonify({'error': 'Erro interno'}), 500`)
Description: Uso de `except:` genérico sem capturar a exceção específica nem logar o traceback.
Impact: Oculta bugs críticos em produção dificultando o debugging.
Recommendation: Capturar exceções específicas (ex: `SQLAlchemyError`, `Exception as e`) e logar o erro.

### [HIGH] Ausência de Paginação em Consultas de Listagem
File: routes/task_routes.py:10
Description: `Task.query.all()` retorna todas as tarefas do banco sem paginação ou filtros por página.
Impact: Performance degradada com o crescimento da base de dados.
Recommendation: Implementar paginação com Flask-SQLAlchemy `paginate()`.

### [HIGH] Acoplamento de Serviços de Notificação Inline
File: routes/task_routes.py / services/notification_service.py
Description: Serviço de notificação chamado diretamente sem fila ou assincronicidade dentro do fluxo transacional da rota.
Impact: Lentidão na resposta da API se o serviço externo demorar ou falhar.
Recommendation: Utilizar mensageria ou execução assíncrona.

### [MEDIUM] Validação de Datas Frágil
File: routes/task_routes.py:110
Description: Conversão manual de string para data com `datetime.strptime(due_date, '%Y-%m-%d')` envolvida em bloco `try/except` básico.
Impact: Mensagens de erro pouco descritivas para o cliente da API.
Recommendation: Utilizar validação de schema (Pydantic / Marshmallow).

### [MEDIUM] Duplicação de Lógica de Serialização (to_dict)
File: models/task.py
Description: Métodos `to_dict()` manuais repetidos em múltiplos models (`Task`, `User`, `Category`).
Impact: Código boilerplate desnecessário.
Recommendation: Utilizar Flask-Marshmallow ou serializador base.

### [MEDIUM] Falta de Rate Limiting e Proteção de Endpoints
File: app.py
Description: Endpoints de criação e listagem abertos sem controle de taxa de requisições.
Impact: Sujeito a ataques de negação de serviço (DoS) ou brute-force.
Recommendation: Integrar `Flask-Limiter`.

### [LOW] Nomenclatura e Logs com Print
File: routes/task_routes.py:130 (`print(f"Task criada: ...")`)
Description: Uso de `print()` em vez de logger estruturado.
Impact: Logs não padronizados.
Recommendation: Substituir por `logging.getLogger()`.

### [LOW] Arquivo de Seed Acoplado ao Runtime
File: seed.py
Description: Script de seed executado de forma manual sem comando CLI estruturado do Flask.
Impact: Risco de execução acidental em produção.
Recommendation: Transformar em Flask CLI command (`@app.cli.command()`).

### [LOW] Falta de Type Hints nas Rotas
File: routes/task_routes.py
Description: Parâmetros de rota e retorno sem tipagem estática.
Impact: Menor clareza de contrato de API no código.
Recommendation: Adicionar type hints.

================================
Total: 12 findings analyzed
================================
