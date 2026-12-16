# Requisitos do Sistema

## 1. Perfis de acesso

O sistema possuirá três perfis principais de usuários:

### 1.1 Profissional da Biblioteca

- Cadastrar, consultar, editar e inativar livros.
- Gerenciar exemplares físicos.
- Cadastrar e gerenciar leitores.
- Registrar empréstimos e devoluções.
- Consultar atrasos e histórico de movimentações.
- Gerar relatórios da biblioteca.

### 1.2 Gestão Escolar

- Consultar o acervo.
- Consultar informações sobre empréstimos e devoluções.
- Visualizar indicadores e relatórios administrativos.
- Acompanhar a situação geral da biblioteca.

### 1.3 Desenvolvedor

- Gerenciar configurações técnicas.
- Gerenciar contas e permissões de acesso.
- Realizar manutenção e atualizações.
- Consultar registros técnicos e de auditoria, respeitando as autorizações de acesso aos dados pessoais.

## 2. Requisitos funcionais

### RF01 — Autenticação

O sistema deverá permitir acesso por meio de usuário e senha individuais.

### RF02 — Controle de permissões

O sistema deverá restringir funcionalidades conforme o perfil do usuário.

### RF03 — Cadastro de livros

O sistema deverá permitir cadastrar, consultar, editar e inativar títulos do acervo.

### RF04 — Controle de exemplares

O sistema deverá controlar individualmente cada exemplar físico de um título.

### RF05 — Cadastro de leitores

O sistema deverá permitir cadastrar, consultar, editar e inativar leitores.

### RF06 — Empréstimos

O sistema deverá registrar empréstimos vinculados a leitores e exemplares físicos.

### RF07 — Devoluções

O sistema deverá registrar devoluções e atualizar a disponibilidade dos exemplares.

### RF08 — Controle de atrasos

O sistema deverá identificar empréstimos com prazo de devolução vencido.

### RF09 — Renovação

O sistema deverá permitir renovar empréstimos conforme as regras configuradas.

### RF10 — Histórico

O sistema deverá manter o histórico das movimentações realizadas.

### RF11 — Relatórios

O sistema deverá disponibilizar relatórios administrativos e operacionais.

### RF12 — Auditoria

O sistema deverá registrar operações relevantes e identificar o usuário responsável.

## 3. Requisitos não funcionais

### RNF01 — Segurança

O sistema deverá proteger o acesso às informações por meio de autenticação e controle de permissões.

### RNF02 — Proteção de dados

O sistema deverá respeitar os princípios da Lei Geral de Proteção de Dados (LGPD), coletando somente informações necessárias.

### RNF03 — Usabilidade

A interface deverá ser simples, intuitiva e adequada à rotina dos profissionais da biblioteca.

### RNF04 — Manutenção

O código deverá ser organizado em módulos, facilitando correções e futuras melhorias.

### RNF05 — Expansibilidade

A arquitetura deverá permitir uma futura expansão para outras unidades escolares.

### RNF06 — Rastreabilidade

As operações relevantes deverão possuir registros de data, horário e usuário responsável.

## 4. Observações

Os requisitos deste documento representam uma proposta inicial. As funcionalidades, permissões e regras de negócio deverão ser validadas com os profissionais envolvidos antes da implementação definitiva.

## 5. Regras de cadastro do acervo

### RN01 — Separação entre livros e exemplares

O sistema deverá manter separados o cadastro bibliográfico dos livros e o controle de suas unidades físicas.

### RN02 — Cadastro de novos títulos

O profissional da biblioteca poderá cadastrar um novo título, informando seus dados bibliográficos e, opcionalmente, a quantidade inicial de exemplares.

### RN03 — Inclusão de exemplares

O sistema deverá permitir adicionar novos exemplares a títulos já cadastrados, sem duplicar suas informações bibliográficas.

### RN04 — Identificação individual

Cada exemplar deverá possuir um código único de identificação dentro da biblioteca, permitindo seu controle individual.

### RN05 — Rastreabilidade

Os exemplares deverão manter seu histórico de empréstimos, devoluções e alterações de situação.

## 6. Regras de cadastro e gerenciamento de leitores

### RN06 — Identificação dos leitores

Cada leitor deverá possuir um cadastro individual, identificado por uma matrícula ou código escolar único dentro da unidade escolar.

### RN07 — Tipos de leitores

O sistema deverá permitir classificar os leitores como estudantes, professores ou funcionários.

### RN08 — Atualização de turma

O cadastro do estudante deverá ser atualizado quando houver mudança de turma ou ano escolar, preservando sua identificação e seu histórico de movimentações.

### RN09 — Histórico do leitor

O sistema deverá manter o histórico de empréstimos e devoluções associado ao cadastro individual do leitor.

### RN10 — Inativação de leitores

O sistema deverá permitir inativar leitores que não façam mais parte da comunidade escolar, preservando seus registros históricos.

### RN11 — Reativação de leitores

O sistema poderá permitir a reativação de cadastros anteriormente inativados, mediante autorização de usuário com permissão adequada.

## 7. Dados e regras de cadastro dos livros

O cadastro de livros deverá armazenar as informações bibliográficas de cada obra. O sistema deverá permitir o registro de livros mesmo quando algumas informações não estiverem disponíveis.

### 7.1. Campos do cadastro

| Campo | Obrigatório | Descrição |
| ----- | ----------- | --------- |
| Título | Sim | Nome da obra |
| Autor(es) | Sim | Nome do autor ou autores |
| Editora | Não | Editora responsável pela publicação |
| Ano de publicação | Não | Ano de publicação da edição |
| ISBN | Não | Identificador internacional do livro |
| Categoria/gênero | Não | Classificação da obra |
| Descrição | Não | Informações complementares sobre o livro |

### 7.2. Regras de cadastro

- O título e o autor deverão ser informados no cadastro.
- O ISBN será opcional.
- O sistema deverá permitir cadastrar livros sem ISBN.
- Quando informado, o ISBN deverá ser armazenado para identificação bibliográfica da obra.
- O cadastro bibliográfico deverá ser independente da quantidade de exemplares físicos.
- Um mesmo título poderá possuir vários exemplares vinculados ao seu cadastro.
- A inclusão de novos exemplares não deverá exigir o preenchimento novamente dos dados bibliográficos.