# Regras de Negócio

## 1. Empréstimos

- RN001: O prazo inicial de empréstimo será de 10 dias corridos.
- RN002: Cada leitor poderá manter até 2 exemplares emprestados simultaneamente.
- RN003: Cada empréstimo poderá ser renovado uma vez.
- RN004: Leitores com empréstimos em atraso não poderão realizar novos empréstimos.
- RN005: O sistema permitirá devoluções parciais de uma retirada com vários exemplares.
- RN006: Cada exemplar deverá possuir seu próprio registro de empréstimo e devolução.
- RN007: O histórico de empréstimos deverá ser preservado.

## 2. Exemplares

- RN008: Cada exemplar deverá possuir um código individual e único.
- RN009: Somente exemplares disponíveis poderão ser emprestados.
- RN010: Exemplares em manutenção, danificados ou perdidos não poderão ser emprestados.
- RN011: O sistema deverá preservar o histórico de movimentações de cada exemplar.

## 3. Leitores

- RN012: Cada leitor deverá possuir um cadastro individual.
- RN013: A mudança de turma não deverá gerar um novo cadastro.
- RN014: A inativação de um leitor não deverá apagar seu histórico.
- RN015: A matrícula ou código escolar deverá ser único dentro da unidade escolar.

## 4. Usuários do sistema

- RN016: Cada usuário deverá possuir credenciais individuais.
- RN017: As funcionalidades disponíveis dependerão das permissões do perfil.
- RN018: Operações relevantes deverão identificar o usuário responsável.

## 5. Configurações administrativas

Os valores abaixo serão utilizados inicialmente para desenvolvimento e testes:

| Configuração | Valor inicial |
| ----------------- | ------------------ |
| Prazo de empréstimo | 10 dias corridos |
| Limite de exemplares | 2 |
| Renovações permitidas | 1 |
| Bloqueio por atraso | Ativado |

Esses parâmetros deverão ser configuráveis, sem necessidade de alterar o código-fonte.

## 6. Observação

As regras deste documento são provisórias e deverão ser validadas com os responsáveis pela biblioteca e pela gestão escolar antes da utilização institucional.
