# Problemas e Soluções

Documento vivo para registrar problemas encontrados durante o desenvolvimento, suas causas e resoluções.

## Formato

Cada entrada deve incluir:

- **Data/Contexto**: quando/onde ocorreu.
- **Sintoma**: erro, falha ou comportamento observado.
- **Causa**: motivo raiz identificado.
- **Resolução**: mudança aplicada.
- **Lição/Prevenção**: como evitar recorrência.

---

## 2026-12-02 - `test_read_users` falhava e exposição de senha no endpoint de listagem

**Contexto**: Implementação/teste do endpoint `GET /users/`.

**Sintoma**:
- `poetry run pytest tests/test_app.py::test_read_users -v` falhava com `AssertionError: assert [] == {'users': [...]}` quando executado isoladamente.
- Ao executar a suíte completa, falhava com formato diferente: a API retornava uma lista `[...]`, mas o teste esperava `{'users': [...]}`.
- Requisito funcional: a resposta de leitura de usuários não deve incluir `userPassword`.

**Causa**:
1. **Formato de resposta incorreto no teste**: o endpoint `GET /users/` (`initially_zero/app.py`) declara `response_model=list[UserSchemaPublic]` e retorna `database` diretamente; a resposta correta é uma lista de usuários, não um objeto com chave `users`.
2. **Estado compartilhado entre testes**: `database` é uma lista em memória no módulo `initially_zero.app`. O fixture `client` em `tests/conftest.py` não limpava esse estado; um teste isolado encontrava a lista vazia, enquanto a suíte completa sofria acoplamento pela ordem/efeitos colaterais.
3. **Exposição de senha**: já estava mitigada pelo contrato da API (`UserSchemaPublic` não inclui `userPassword`), mas faltava asserção explícita no teste para garantir o requisito.

**Resolução**:
- `tests/conftest.py`: importar `database` de `initially_zero.app` e chamar `database.clear()` antes de criar o `TestClient`.
- `tests/test_app.py`: em `test_read_users`, criar usuário via `POST /users/`, validar `GET /users/` como lista de objetos públicos e adicionar `assert 'userPassword' not in response.json()[0]`.

**Lição/Prevenção**:
- Limpar estado global/em memória em fixtures de teste.
- Garantir que testes sejam independentes e executáveis isoladamente.
- Validar não apenas o formato esperado, mas também ausência de campos sensíveis (`userPassword`) nas respostas públicas.
