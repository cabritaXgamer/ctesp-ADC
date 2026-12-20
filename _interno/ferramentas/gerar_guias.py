"""Gera os guias passo a passo de cada fase e as pastas de ficheiros por commit.

O texto próprio de cada unidade de trabalho (issue, pull request, como testar,
explicação do código) é escrito à mão em ``_interno/fases/fase-N/``. Tudo o
que se repete de unidade para unidade (criar o ramo, copiar e gravar os
commits, abrir o pull request, rever, juntar) é escrito aqui uma só vez. Os
dados que vêm do Git (ficheiros de cada commit, mensagens) são lidos do
repositório de código, para nunca ficarem trocados.

Utilização, a partir da pasta ``_guias``::

    python _interno/ferramentas/gerar_guias.py

Ficheiros lidos (todos dentro de ``_interno``):

``config.json``
    Endereço dos dois repositórios, nomes dos membros e quem é dono do oficial.
``fases/fase-N/fase.md``
    Dados da fase. Cabeçalho: ``numero``, ``titulo``, ``testes``, na última
    fase ``ultima: sim`` (muda o texto do fecho) e, numa fase já replicada,
    ``fechada: sim`` (deixa de ser gerada). Secções: ``entrega``,
    ``verificacao``, ``trello``.
``fases/fase-N/<id>.md``
    Uma unidade de trabalho. Cabeçalho: ``id``, ``titulo``, ``ramo``,
    ``quem``, ``revisor``, ``milestone`` e ``tipo``:

    * ``tarefa`` — quem faz cria a issue (secção ``issue``);
    * ``stories`` — as issues já existem; ``stories`` lista os identificadores
      e a secção ``criterios`` tem os critérios de aceitação de cada uma;
    * ``release`` — ramo ``release/...``, pull request para ``main``, tag e
      regresso ao ``develop``; ``versao`` no cabeçalho e secção ``notas``.

    Secções comuns: ``resumo``, ``pr``, ``testar``, ``verificar``, ``explicacao``.
``fases/fase-N/extra-<pessoa>.md``
    Passos adicionais de uma pessoa. Cada secção ``passo: Título`` é um passo.
    O cabeçalho pode ter ``quando``, o texto da coluna "Quando" da tabela dos
    passos (por omissão, "Em qualquer altura durante a fase").
``modelos/*.md``
    Páginas soltas com marcadores ``{{REPO_A}}``, ``{{REPO_B}}``, etc.

Ficheiros escritos na pasta ``_guias``: ``fase-N/README.md``,
``fase-N/<pessoa>.md``, ``fase-N/ficheiros/<id>/commit-<n>/`` e
``fase-N/ficheiros/manifesto.json`` (usado por ``copiar.py`` e ``verificar.py``).
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

#: Pasta ``_guias/_interno``.
INTERNO = Path(__file__).resolve().parent.parent

#: Pasta ``_guias`` (o ramo ``guias`` do repositório de trabalho).
GUIAS = INTERNO.parent

#: Pasta do repositório de código (a pasta acima de ``_guias``).
REPO = GUIAS.parent

#: Ramo de integração onde as unidades são fundidas.
RAMO_INTEGRACAO = "develop"

#: Linha que as issues das user stories têm no lugar dos critérios de aceitação.
LINHA_CRITERIOS = "A detalhar quando a story entrar no Sprint Backlog."


# --------------------------------------------------------------------------
# Leitura do Git
# --------------------------------------------------------------------------


def git(*argumentos: str) -> str:
    """Executa um comando git no repositório de código e devolve a saída."""
    resultado = subprocess.run(
        ["git", "-c", "core.quotepath=false", *argumentos],
        cwd=REPO,
        check=True,
        capture_output=True,
        encoding="utf-8",
    )
    return resultado.stdout.strip()


def git_bytes(*argumentos: str) -> bytes:
    """Executa um comando git e devolve a saída tal como está, sem a converter em texto."""
    return subprocess.run(["git", *argumentos], cwd=REPO, check=True, capture_output=True).stdout


def merge_do_ramo(ramo: str) -> str:
    """Devolve o commit de merge que fundiu um ramo em ``develop``."""
    ponta = git("rev-parse", ramo)
    for merge in git("rev-list", "--first-parent", "--merges", RAMO_INTEGRACAO).split():
        if git("rev-parse", f"{merge}^2") == ponta:
            return merge
    raise SystemExit(f"O ramo {ramo} não foi fundido em {RAMO_INTEGRACAO}.")


def commits_do_ramo(ramo: str) -> list[dict]:
    """Devolve os commits de um ramo, do mais antigo para o mais recente."""
    merge = merge_do_ramo(ramo)
    commits = []
    for sha in git("rev-list", "--reverse", "--no-merges", f"{merge}^1..{merge}^2").split():
        mensagem = git("log", "-1", "--format=%s", sha)
        if '"' in mensagem:
            raise SystemExit(f"A mensagem do commit {sha} tem aspas: {mensagem}")
        ficheiros, apagar = [], []
        for linha in git("diff-tree", "--no-commit-id", "--name-status", "-r", "--no-renames", sha).splitlines():
            estado, caminho = linha.split("\t", 1)
            (apagar if estado == "D" else ficheiros).append(caminho)
        commits.append(
            {
                "sha": sha,
                "mensagem": mensagem,
                "ficheiros": ficheiros,
                "apagar": apagar,
                "resumo": git("show", "--shortstat", "--format=", sha).strip(),
                "tree_antes": git("rev-parse", f"{sha}^^{{tree}}"),
                "tree_depois": git("rev-parse", f"{sha}^{{tree}}"),
            }
        )
    return commits


def fim_de_linha_crlf(caminho: str) -> bool:
    """Diz se um ficheiro deve ficar com fins de linha do Windows (CRLF)."""
    return git("check-attr", "eol", "--", caminho).endswith(": crlf")


# --------------------------------------------------------------------------
# Leitura dos ficheiros escritos à mão
# --------------------------------------------------------------------------


def ler_ficheiro(caminho: Path) -> tuple[dict, list[tuple[str, str]]]:
    """Lê um ficheiro com cabeçalho e secções.

    O cabeçalho fica entre duas linhas ``---`` e tem pares ``chave: valor``.
    Cada secção começa numa linha ``@@ nome`` e vai até à secção seguinte.

    :return: O cabeçalho e a lista de ``(nome, texto)`` das secções, por ordem.
    """
    texto = caminho.read_text(encoding="utf-8")
    cabecalho: dict = {}
    if texto.startswith("---\n"):
        bloco_cabecalho, texto = texto[4:].split("\n---\n", 1)
        for linha in bloco_cabecalho.splitlines():
            chave, _, valor = linha.partition(":")
            cabecalho[chave.strip()] = valor.strip()
    seccoes: list[tuple[str, str]] = []
    nome, linhas = None, []
    for linha in texto.splitlines():
        if linha.startswith("@@ "):
            if nome is not None:
                seccoes.append((nome, "\n".join(linhas).strip()))
            nome, linhas = linha[3:].strip(), []
        else:
            linhas.append(linha)
    if nome is not None:
        seccoes.append((nome, "\n".join(linhas).strip()))
    return cabecalho, seccoes


def sem_acentos(texto: str) -> str:
    """Devolve o texto em minúsculas e sem acentos, para nomes de ficheiros."""
    normal = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in normal if unicodedata.category(c) != "Mn")


def bloco(texto: str, linguagem: str = "") -> str:
    """Envolve um texto num bloco de código Markdown.

    Se o próprio texto tiver um bloco de código, a cerca de fora leva mais
    um acento grave do que a maior de dentro, para o bloco não acabar a meio.
    """
    maior = max((len(cerca) for cerca in re.findall(r"`{3,}", texto)), default=2)
    cerca = "`" * (maior + 1)
    return f"{cerca}{linguagem}\n{texto}\n{cerca}"


def cards(u: dict) -> str:
    """Devolve ``"o card da story A04"`` ou ``"os cards das stories A05 e A06"``."""
    stories = [s.strip() for s in u["stories"].split(",")]
    if len(stories) == 1:
        return f"o card da story {stories[0]}"
    return f"os cards das stories {', '.join(stories[:-1])} e {stories[-1]}"


def plural(n: int, singular: str, plural_: str) -> str:
    """Devolve ``"1 ficheiro"`` ou ``"3 ficheiros"``."""
    return f"{n} {singular if n == 1 else plural_}"


def pagina(pessoa: str) -> str:
    """Nome do ficheiro da página de uma pessoa."""
    return f"{sem_acentos(pessoa)}.md"


def passos_texto(vez: dict) -> str:
    """Texto "passo N" ou "passos N a M" de uma vez."""
    if vez["primeiro"] == vez["ultimo"]:
        return f"passo {vez['primeiro']}"
    return f"passos {vez['primeiro']} a {vez['ultimo']}"


def ref(vez: dict) -> str:
    """Ligação para os passos de uma vez, na página da pessoa que a faz."""
    return f"[página de {vez['pessoa']}]({pagina(vez['pessoa'])}), {passos_texto(vez)}"


def criterios_por_story(u: dict) -> dict[str, str]:
    """Separa a secção ``criterios`` de uma unidade pelos títulos ``### ID``."""
    resultado, atual, linhas = {}, None, []
    for linha in u.get("criterios", "").splitlines():
        if linha.startswith("### "):
            if atual:
                resultado[atual] = "\n".join(linhas).strip()
            atual, linhas = linha[4:].strip(), []
        else:
            linhas.append(linha)
    if atual:
        resultado[atual] = "\n".join(linhas).strip()
    return resultado


# --------------------------------------------------------------------------
# Passos comuns
# --------------------------------------------------------------------------


def passo_confirmar(u: dict, anterior: dict | None, config: dict) -> tuple[str, str]:
    """Passo em que quem faz a unidade confirma que a anterior já está junta."""
    b = config["repo_b"]
    if anterior is None:
        corpo = (
            "A fase anterior tem de estar fechada: todos os pull requests juntos e o `develop` do teu computador "
            "atualizado. Se for a primeira fase, tens de ter feito a [Preparação](../preparacao.md)."
        )
    else:
        corpo = (
            f"Esta unidade assenta na anterior. O pull request **{anterior['titulo']}** "
            f"(unidade {anterior['id']}) tem de estar junto ao `develop`.\n\n"
            f"Abre {b}/pulls?q=is%3Apr+is%3Amerged e confirma que ele está na lista, com o símbolo roxo "
            "**Merged**. Se não estiver, espera: ainda não podes começar."
        )
    return ("Confirma que podes começar", corpo)


def passo_issue(u: dict, config: dict) -> tuple[str, str]:
    """Passo da issue: criá-la (tarefa, release) ou ficar com as que já existem (stories)."""
    b = config["repo_b"]
    if u["tipo"] != "stories":
        return (
            f"Cria a issue da unidade {u['id']}",
            "A issue é o registo, no GitHub, do trabalho que vai ser feito. "
            "Um pull request fecha-a sozinho mais à frente.\n\n"
            f"**a)** Abre {b}/issues e clica no botão verde **New issue**. "
            "Se aparecer uma lista de modelos, escolhe **Tarefa**.\n\n"
            "**b)** No campo do título, apaga o que lá estiver e cola:\n\n"
            + bloco(f"[{u['id']}] {u['titulo']}", "text")
            + "\n\n**c)** Na caixa grande de texto, apaga o que lá estiver e cola:\n\n"
            + bloco(u["issue"], "markdown")
            + "\n\n**d)** Na coluna da direita, escolhe:\n\n"
            "- **Assignees:** tu (clica em *assign yourself*)\n"
            "- **Labels:** `tarefa`\n"
            f"- **Milestone:** `{u['milestone']}`\n\n"
            "**e)** Clica no botão verde **Create** (em alguns ecrãs chama-se *Submit new issue*).\n\n"
            "**f)** Repara no número que aparece a seguir ao título, por exemplo `#40`. "
            "Aponta-o: vais precisar dele mais à frente.",
        )
    stories = [s.strip() for s in u["stories"].split(",")]
    criterios = criterios_por_story(u)
    linhas = [
        f"As issues desta unidade já existem: foram criadas na Fase 0, uma por user story. "
        f"Esta unidade tem {plural(len(stories), 'issue', 'issues')}: {', '.join(stories)}. "
        "Vais ficar responsável por elas e escrever os critérios de aceitação, que dizem o que tem de "
        "funcionar para a story estar feita.\n\n"
        "Para cada uma:\n\n"
        "**a)** Abre a ligação indicada e clica na issue.\n\n"
        "**b)** Na coluna da direita, em **Assignees**, clica em *assign yourself*.\n\n"
        "**c)** No canto superior direito da descrição da issue, clica nos três pontos **…** e em **Edit**.\n\n"
        f"**d)** Apaga a linha `{LINHA_CRITERIOS}` e cola no lugar dela os critérios indicados aqui.\n\n"
        "**e)** Clica em **Save** (em alguns ecrãs chama-se *Update comment*).\n\n"
        "**f)** Aponta o número da issue, que aparece a seguir ao título, por exemplo `#12`.\n"
    ]
    for story in stories:
        if story not in criterios:
            raise SystemExit(f"Unidade {u['id']}: faltam os critérios de {story}.")
        linhas.append(
            f"**Issue {story}** — {b}/issues?q=is%3Aissue+in%3Atitle+%22%5B{story}%5D%22\n\n"
            + bloco(criterios[story], "markdown")
            + "\n"
        )
    linhas.append(
        f"Por fim, no quadro Trello, move {cards(u)} de **Sprint Backlog** para **Work In Progress**."
    )
    return (f"Fica com as issues da unidade {u['id']}", "\n".join(linhas))


def passo_ramo(u: dict, config: dict) -> tuple[str, str]:
    """Passo em que se atualizam as duas pastas e se cria o ramo."""
    oficial, trabalho, ramo = config["pasta_oficial"], config["pasta_trabalho"], u["ramo"]
    return (
        "Atualiza as duas pastas e cria o ramo",
        f"No terminal, dentro da pasta `{oficial}`:\n\n"
        + bloco(f"git -C ../{trabalho} pull\ngit switch develop\ngit pull\ngit switch -c {ramo}", "bash")
        + "\n\n| Comando | O que faz |\n|---|---|\n"
        f"| `git -C ../{trabalho} pull` | Atualiza a pasta do repositório de trabalho, sem saíres da pasta onde estás. "
        "É de lá que vais copiar os ficheiros |\n"
        "| `git switch develop` | Muda para o ramo `develop` do repositório oficial |\n"
        "| `git pull` | Atualiza o teu `develop` com o que o grupo já juntou no GitHub |\n"
        f"| `git switch -c {ramo}` | Cria um ramo novo a partir do `develop` e muda para ele. É neste ramo que vais trabalhar |\n\n"
        f"**Deves ver**, na última linha: `Switched to a new branch '{ramo}'`.\n\n"
        f"**Se em vez disso aparecer** `fatal: a branch named '{ramo}' already exists`, já tinhas criado este ramo "
        "noutra altura (por exemplo, antes de a unidade anterior estar junta). Continuas no `develop`, já atualizado. "
        "Vê se o ramo antigo tem commits:\n\n"
        + bloco(f"git log --oneline develop..{ramo}", "bash")
        + "\n\n- **Se não aparecer nenhuma linha**, o ramo antigo está vazio. Apaga-o e cria-o outra vez, a partir do "
        "`develop` atualizado:\n\n"
        + bloco(f"git branch -D {ramo}\ngit switch -c {ramo}", "bash")
        + f"\n\n  **Deves ver** `Deleted branch {ramo} (was ...)` e depois `Switched to a new branch '{ramo}'`.\n"
        "- **Se aparecerem linhas**, são commits que já gravaste. Não apagues nada: muda para o ramo com "
        f"`git switch {ramo}` e continua no passo seguinte. Se o `copiar.py` responder com `ERRO`, avisa o grupo "
        "antes de mexer em mais alguma coisa.",
    )


def passo_commits(u: dict, config: dict) -> tuple[str, str]:
    """Passo em que se copiam os ficheiros e se gravam os commits, um a um."""
    trabalho = config["ferramentas"]
    copiar = f"python ../{trabalho}/copiar.py"
    n = len(u["commits"])
    linhas = [
        ("É um só commit. Faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.\n\n" if n == 1 else
           f"São {n} commits. Cada um faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.\n\n")
        + "| Comando | O que faz |\n|---|---|\n"
        f"| `{copiar} {u['id']} 1` | Copia para esta pasta os ficheiros do commit 1 da unidade {u['id']}. "
        f"Eles estão na pasta `{trabalho}/fase-{u['fase']}/ficheiros/{u['id']}/commit-1`. "
        "Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |\n"
        "| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |\n"
        "| `git commit -m \"mensagem\"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |\n\n"
        + ("" if n == 1 else "Faz um commit de cada vez, pela ordem em que estão aqui. ")
        + "Se o primeiro comando responder com `ERRO`, "
        "para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.\n\n"
        "Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. "
        "São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.\n"
    ]
    for i, c in enumerate(u["commits"], start=1):
        lista = ", ".join(f"`{f}`" for f in c["ficheiros"])
        linhas.append(
            (f"**Commit {i} de {n}**\n\n" if n > 1 else "")
            + bloco(f"{copiar} {u['id']} {i}", "bash")
            + f"\n\n**Deves ver** `Copiados {plural(len(c['ficheiros']), 'ficheiro', 'ficheiros')}`: {lista}.\n\n"
            + bloco(f"git add -A\ngit commit -m \"{c['mensagem']}\"", "bash")
            + f"\n\n**Deves ver** uma linha a terminar em `{c['resumo']}`.\n"
        )
    titulo = "Copia e grava o commit" if n == 1 else f"Copia e grava os {n} commits"
    return (titulo, "\n".join(linhas))


def passo_igual(u: dict, config: dict) -> tuple[str, str]:
    """Passo em que se confirma que o ramo ficou igual ao original."""
    verificar = f"python ../{config['ferramentas']}/verificar.py"
    n, ramo = len(u["commits"]), u["ramo"]
    mensagens = "\n".join(f"xxxxxxx {c['mensagem']}" for c in reversed(u["commits"]))
    return (
        "Confirma que ficou igual ao original",
        bloco(f"{verificar} {u['id']}\ngit log --oneline -{n}", "bash")
        + "\n\n| Comando | O que deves ver |\n|---|---|\n"
        f"| `{verificar} {u['id']}` | `Tudo certo: o ramo '{ramo}' está igual ao original no fim da unidade {u['id']}.` "
        "Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |\n"
        + (f"| `git log --oneline -1` | O teu commit |\n\n"
           "O `git log` deve mostrar esta linha. No lugar de `xxxxxxx` aparece um código, que é a identificação "
           "que o Git deu ao commit:\n\n" if n == 1 else
           f"| `git log --oneline -{n}` | Os teus {n} commits, do mais recente para o mais antigo |\n\n"
           "A lista do `git log` deve ser esta. No lugar de `xxxxxxx` aparece um código diferente em cada commit, "
           "que é a identificação que o Git lhe deu:\n\n")
        + bloco(mensagens, "text"),
    )


def passo_push(u: dict) -> tuple[str, str]:
    """Passo em que o ramo é enviado para o GitHub."""
    ramo = u["ramo"]
    return (
        "Envia o ramo para o GitHub",
        bloco(f"git push -u origin {ramo}", "bash")
        + "\n\nO `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. "
        "O `-u` liga o ramo do teu computador ao do GitHub.\n\n"
        f"**Deves ver**, perto do fim: `* [new branch]      {ramo} -> {ramo}`.",
    )


def passo_pull_request(u: dict, config: dict) -> tuple[str, str]:
    """Passo em que se abre o pull request da unidade."""
    b, ramo = config["repo_b"], u["ramo"]
    base = "main" if u["tipo"] == "release" else "develop"
    if u["tipo"] == "stories":
        numeros = (
            "Troca cada `#(número da issue ...)` pelo número que apontaste, por exemplo `#12`. "
            "A palavra `Closes` tem de ficar antes de cada número"
        )
        labels = "`user story`"
    elif u["tipo"] == "release":
        numeros = "Não é preciso trocar nada"
        labels = "`tarefa`"
    else:
        numeros = "Troca `#N` pelo número da issue que apontaste"
        labels = "`tarefa`"
    if base == "main":
        confirmar_base = (
            f"**b)** Confirma, no topo, que está **base: main** e **compare: {ramo}**. O link do ponto a) já abre "
            "com o `main` escolhido. Se estiver **base: develop**, clica aí e escolhe `main`. Uma release vai para "
            "o `main`, que é o ramo das versões entregues.\n\n"
        )
    else:
        confirmar_base = (
            f"**b)** Confirma, no topo, que está **base: develop** e **compare: {ramo}**. "
            "Se a base for `main`, clica aí e escolhe `develop`.\n\n"
        )
    n = len(u["commits"])
    corpo = (
        f"O pull request é o pedido para juntar o teu ramo ao `{base}`. É nele que {u['revisor']} vai rever o teu trabalho.\n\n"
        f"**a)** Abre este link, que já traz o destino e o ramo escolhidos: {b}/compare/{base}...{ramo}?expand=1\n\n"
        + confirmar_base
        + "**c)** No título, cola:\n\n"
        + bloco(u["titulo"], "text")
        + f"\n\n**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. {numeros}:\n\n"
        + bloco(u["pr"], "markdown")
        + "\n\n**e)** Na coluna da direita, escolhe:\n\n"
        f"- **Reviewers:** {u['revisor']} (no GitHub, `{config['utilizadores'][u['revisor']]}`)\n"
        "- **Assignees:** tu\n"
        f"- **Labels:** {labels}\n"
        f"- **Milestone:** `{u['milestone']}`\n\n"
        "**f)** Clica no botão verde **Create pull request**.\n\n"
        f"**g)** No fundo da página aparecem as verificações automáticas ({config.get('verificacoes', '*Testes*, *Documentação*')}). "
        "Espera um ou dois minutos até ficarem com um visto verde."
    )
    if u["tipo"] == "stories":
        corpo += f"\n\n**h)** No Trello, move {cards(u)} para **Ready to Verify**."
    if base == "main":
        corpo += (
            "\n\n**h)** Confirma o destino. Por baixo do título do pull request tem de estar escrito "
            f"`... wants to merge {plural(n, 'commit', 'commits')} into main from {ramo}`. "
            "Se disser `into develop`, **não avises ninguém "
            "ainda**: clica em **Edit**, à direita do título, clica em **base: develop**, escolhe `main`, confirma em "
            "**Change base** e clica em **Save**."
        )
    return ("Abre o pull request", corpo)


def passo_avisar(texto: str, seguinte: dict) -> tuple[str, str]:
    """Passo em que se passa a vez à pessoa seguinte."""
    return (
        f"Avisa {seguinte['pessoa']}",
        f"Diz a {seguinte['pessoa']} que {texto}. A partir daqui é a vez de {seguinte['pessoa']}: {ref(seguinte)}.",
    )


def passo_arrumar(u: dict, quem_juntou: str) -> tuple[str, str]:
    """Passo em que quem fez a unidade atualiza o seu computador depois do merge."""
    ramo = u["ramo"]
    return (
        f"Quando {quem_juntou} disser que juntou, arruma o teu computador",
        bloco(f"git switch develop\ngit pull\ngit branch -d {ramo}", "bash")
        + "\n\n| Comando | O que faz |\n|---|---|\n"
        "| `git switch develop` | Volta ao ramo `develop` |\n"
        "| `git pull` | Traz do GitHub o `develop` já com o teu trabalho junto |\n"
        f"| `git branch -d {ramo}` | Apaga o ramo do teu computador. Já não é preciso: os commits estão no `develop` |",
    )


def passos_abrir_e_ler(u: dict, config: dict) -> list[tuple[str, str]]:
    """Primeiros passos de quem revê: abrir o pull request e ler as alterações."""
    abrir = (
        f"Faz este passo quando {u['quem']} te avisar que o pull request da unidade {u['id']} está pronto.\n\n"
        f"Abre {config['repo_b']}/pulls e clica em **{u['titulo']}**."
    )
    if u["tipo"] == "stories":
        n = len(u["stories"].split(","))
        abrir += (
            "\n\nAntes de mais, confirma que o pull request está ligado às issues. Na descrição tem de haver "
            f"{plural(n, 'linha', 'linhas')} `Closes #` seguida de um número, uma por issue ({u['stories']}), e na "
            "coluna da direita, em **Development**, têm de aparecer essas issues.\n\n"
            f"Se faltar, **não juntes ainda**. Pede a {u['quem']} para clicar nos três pontos **…** da descrição, em "
            "**Edit**, e trocar cada `#(número da issue ...)` pelo número verdadeiro. Sem isto, as issues não fecham "
            "sozinhas quando juntares o pull request."
        )
    return [
        (f"Abre o pull request de {u['quem']}", abrir),
        (
            "Lê as alterações",
            "Clica no separador **Files changed**. A verde estão as linhas acrescentadas e a vermelho as retiradas.\n\n"
            "Não precisas de perceber todas as linhas. Percorre os ficheiros e confirma que correspondem ao que a "
            "descrição do pull request diz. Se tiveres uma dúvida sobre uma linha, passa o rato por cima do número "
            "da linha, clica no `+` azul e escreve a pergunta.",
        ),
    ]


def passo_experimentar_revisor(u: dict, config: dict) -> tuple[str, str]:
    """Passo em que quem revê traz o ramo para o seu computador e o experimenta."""
    ramo, autor = u["ramo"], u["quem"]
    return (
        "Experimenta no teu computador",
        f"No terminal, dentro da pasta `{config['pasta_oficial']}`, atualiza a pasta de trabalho e traz o ramo de {autor}:\n\n"
        + bloco(f"git -C ../{config['pasta_trabalho']} pull\ngit fetch origin\ngit switch {ramo}", "bash")
        + "\n\n| Comando | O que faz |\n|---|---|\n"
        f"| `git -C ../{config['pasta_trabalho']} pull` | Atualiza a pasta do repositório de trabalho. Sem isto, "
        "o `verificar.py` não conhece as unidades desta fase |\n"
        f"| `git fetch origin` | Vai ver o que há de novo no GitHub, incluindo o ramo de {autor}. Não mexe nos teus ficheiros |\n"
        f"| `git switch {ramo}` | Cria no teu computador uma cópia desse ramo e muda para ela |\n\n"
        f"**Deves ver** `Switched to a new branch '{ramo}'`.\n\n"
        "Agora experimenta:\n\n" + u["testar"] + "\n\nConfirma também:\n\n" + u["verificar"],
    )


def passo_aprovar(autor: str) -> tuple[str, str]:
    """Passo em que quem revê aprova o pull request."""
    return (
        "Aprova",
        "**a)** Na página do pull request, separador **Files changed**, clica no botão verde **Review changes** "
        "(em alguns ecrãs chama-se *Submit review*).\n\n"
        "**b)** Escreve o que verificaste, pelas tuas palavras. Por exemplo: que correste a aplicação, o que "
        "experimentaste e o que viste.\n\n"
        "**c)** Escolhe **Approve** e clica em **Submit review**.\n\n"
        "Se encontraste um problema, escolhe **Request changes** em vez de **Approve**, descreve o problema e "
        f"avisa {autor}. Não avances para o passo seguinte.",
    )


def passo_merge(destino: str, apagar_ramo: bool, extra: str = "") -> tuple[str, str]:
    """Passo em que quem revê junta o pull request."""
    if apagar_ramo:
        fim = "**e)** Clica em **Delete branch**. O ramo já não é preciso: os commits ficaram no " f"`{destino}`.\n\n"
    else:
        fim = (
            "**e)** **Não cliques em Delete branch.** O ramo deste pull request é o `main`, que tem de continuar "
            "a existir.\n\n"
        )
    return (
        f"Junta o pull request ao {destino} (merge)",
        "**a)** Volta ao separador **Conversation** e desce até ao fundo da página.\n\n"
        "**b)** Confirma que as verificações automáticas têm um visto verde.\n\n"
        "**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou "
        "*Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.\n\n"
        "**d)** Clica em **Merge pull request** e depois em **Confirm merge**.\n\n"
        + fim
        + "**Deves ver** o símbolo roxo **Merged** no topo da página."
        + extra,
    )


def passo_atualizar_e_verificar(u: dict, config: dict, apagar: str | None) -> tuple[str, str]:
    """Passo em que se atualiza o ``develop`` e se confirma que ficou igual ao original."""
    verificar = f"python ../{config['ferramentas']}/verificar.py"
    comandos = ["git switch develop", "git pull"]
    tabela = (
        "| `git switch develop` | Volta ao ramo `develop` |\n"
        "| `git pull` | Traz do GitHub o `develop` com o pull request já junto |\n"
    )
    if apagar:
        comandos.append(f"git branch -d {apagar}")
        tabela += f"| `git branch -d {apagar}` | Apaga a cópia do ramo que criaste para experimentar |\n"
    comandos.append(f"{verificar} {u['id']}")
    tabela += (
        f"| `{verificar} {u['id']}` | Confirma que o `develop` do repositório oficial ficou igual ao original "
        f"no fim da unidade {u['id']} |\n"
    )
    return (
        "Atualiza o teu computador e confirma o resultado",
        bloco("\n".join(comandos), "bash")
        + "\n\n| Comando | O que faz |\n|---|---|\n"
        + tabela
        + f"\n**Deves ver** `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade {u['id']}.`\n\n"
        "Se aparecer `ERRO`, não avancem. Copia a mensagem e passa-a a Fabio, para a enviar ao Claude.",
    )


def texto_seguinte(pessoa: str, seguinte: dict | None) -> str:
    """Frase que diz quem continua depois de uma vez terminar."""
    if seguinte is None:
        return "Esta era a última vez da fase. Falta o fecho, descrito na [página da fase](README.md)."
    if seguinte["pessoa"] == pessoa:
        return f"A vez seguinte é tua: continua no passo {seguinte['primeiro']}."
    return f"Diz também a {seguinte['pessoa']} que já pode avançar ({ref(seguinte)})."


# --------------------------------------------------------------------------
# Vezes: o que cada pessoa faz, por ordem
# --------------------------------------------------------------------------


def vez_autor(vez: dict, ctx: dict) -> list[tuple[str, str]]:
    """Passos de quem faz uma unidade normal (tarefa ou user stories)."""
    u, config = vez["unidade"], ctx["config"]
    revisao = ctx["seguinte"]
    return [
        passo_confirmar(u, ctx["unidade_anterior"], config),
        passo_issue(u, config),
        passo_ramo(u, config),
        passo_commits(u, config),
        passo_igual(u, config),
        ("Experimenta o que gravaste", u["testar"]),
        passo_push(u),
        passo_pull_request(u, config),
        passo_avisar(f"o pull request da unidade {u['id']} está pronto para rever", revisao),
        passo_arrumar(u, u["revisor"]),
    ]


def vez_revisor(vez: dict, ctx: dict) -> list[tuple[str, str]]:
    """Passos de quem revê e junta uma unidade normal."""
    u, config = vez["unidade"], ctx["config"]
    autoria = ctx["anterior"]
    extra = " As issues da unidade ficam fechadas sozinhas."
    if u["tipo"] == "stories":
        extra += f"\n\n**f)** No Trello, move {cards(u)} para **Ready**."
    return [
        *passos_abrir_e_ler(u, config),
        passo_experimentar_revisor(u, config),
        passo_aprovar(u["quem"]),
        passo_merge("develop", True, extra),
        passo_atualizar_e_verificar(u, config, u["ramo"]),
        (
            "Avisa o grupo",
            f"Diz a {u['quem']} que o pull request está junto e que já pode arrumar o computador "
            f"(passo {autoria['ultimo']} da [página de {u['quem']}]({pagina(u['quem'])})).\n\n"
            + texto_seguinte(vez["pessoa"], ctx["seguinte"]),
        ),
    ]


def vez_release_preparar(vez: dict, ctx: dict) -> list[tuple[str, str]]:
    """Release, primeira parte: quem a faz prepara o ramo e abre o pull request para ``main``."""
    u, config = vez["unidade"], ctx["config"]
    return [
        passo_confirmar(u, ctx["unidade_anterior"], config),
        passo_issue(u, config),
        passo_ramo(u, config),
        passo_commits(u, config),
        passo_igual(u, config),
        ("Experimenta o que gravaste", u["testar"]),
        passo_push(u),
        passo_pull_request(u, config),
        passo_avisar(f"o pull request da release {u['versao']} está pronto para rever", ctx["seguinte"]),
    ]


def vez_release_rever(vez: dict, ctx: dict) -> list[tuple[str, str]]:
    """Release, segunda parte: quem revê aprova e junta ao ``main``."""
    u, config = vez["unidade"], ctx["config"]
    ramo = u["ramo"]
    return [
        *passos_abrir_e_ler(u, config),
        passo_experimentar_revisor(u, config),
        passo_aprovar(u["quem"]),
        (
            "Confirma que o pull request vai para o main",
            "Este é o único pull request da fase que não vai para o `develop`. Se for junto ao ramo errado, o `main` "
            "fica sem a versão e a tag fica no sítio errado.\n\n"
            "Por baixo do título do pull request tem de estar escrito "
            f"`... wants to merge {plural(len(u['commits']), 'commit', 'commits')} into main from {ramo}`.\n\n"
            f"Se disser `into develop`, **não juntes**. Avisa {u['quem']}, que corrige o destino no botão **Edit**, "
            "à direita do título. Depois de corrigido, atualiza a página e confirma outra vez.",
        ),
        passo_merge("main", True),
        (
            "Arruma o teu computador",
            bloco(f"git switch develop\ngit branch -D {ramo}", "bash")
            + "\n\n| Comando | O que faz |\n|---|---|\n"
            "| `git switch develop` | Volta ao ramo `develop` |\n"
            f"| `git branch -D {ramo}` | Apaga a cópia do ramo que criaste para experimentar. O `-D` maiúsculo é preciso "
            "porque o `develop` ainda não tem estes commits: chegam lá no pull request seguinte |",
        ),
        passo_avisar(f"a release {u['versao']} já está no `main`", ctx["seguinte"]),
    ]


def vez_release_publicar(vez: dict, ctx: dict) -> list[tuple[str, str]]:
    """Release, terceira parte: quem a faz publica a versão e pede o regresso ao ``develop``."""
    u, config = vez["unidade"], ctx["config"]
    b, versao = config["repo_b"], u["versao"]
    numero = versao.lstrip("v")
    return [
        (
            f"Confirma que o main já tem a versão {numero}",
            f"Faz este passo quando {u['revisor']} te avisar que a release está no `main`.\n\n"
            "A tag vai ser criada no `main`. Se o `main` ainda não tiver a versão nova, a tag fica a marcar o código "
            f"da versão anterior.{config.get('nota_tag', ' Foi o que aconteceu nas duas primeiras fases.')}\n\n"
            f"Abre {b}/blob/main/{config.get('ficheiro_versao', 'gestor_campanhas/__init__.py')}\n\n"
            "**Deves ver** a linha `"
            + config.get("linha_versao", '__version__ = "{numero}"').replace("{numero}", numero)
            + "`.\n\n"
            f"Se vires outra versão, **não publiques a release**. O pull request foi junto ao `develop` em vez do "
            f"`main`. Avisa {u['revisor']} e corrijam assim: abre {b}/compare/main...develop?expand=1, cria um pull "
            f"request com o título `Release {versao}`, {u['revisor']} aprova e junta, e só depois voltas a este passo.",
        ),
        (
            f"Publica a release {versao} no GitHub",
            "Publicar a release cria a **tag**, uma etiqueta que marca para sempre o commit desta versão.\n\n"
            f"**a)** Abre {b}/releases/new\n\n"
            f"**b)** Clica em **Choose a tag**, escreve `{versao}` e clica em **Create new tag: {versao} on publish**.\n\n"
            "**c)** Em **Target**, escolhe `main`.\n\n"
            "**d)** Em **Release title**, cola:\n\n"
            + bloco(f"{versao} — {u['nome_fase']}", "text")
            + "\n\n**e)** Na caixa de texto, cola:\n\n"
            + bloco(u["notas"], "markdown")
            + "\n\n**f)** Clica em **Publish release**.\n\n"
            f"**Deves ver** a página da release, e a tag `{versao}` em {b}/tags. Na linha da tag aparece o commit "
            f"`Merge pull request ... from .../{u['ramo']}`. Se aparecer outro commit, o **Target** ficou errado: "
            "avisa o grupo antes de continuar.",
        ),
        (
            "Abre o pull request que leva a release para o develop",
            "A release está no `main`, mas o `develop` ainda não tem os commits dela (a versão nova e o registo de "
            "alterações). Este pull request leva-os para lá, para os dois ramos ficarem alinhados.\n\n"
            f"**a)** Abre {b}/compare/develop...main\n\n"
            "**b)** Confirma, no topo, que está **base: develop** e **compare: main**, e clica em **Create pull request**.\n\n"
            "**c)** No título, cola:\n\n"
            + bloco(f"Juntar a release {versao} ao develop", "text")
            + "\n\n**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. "
            "Troca `#N` pelo número da issue da release, que apontaste no início:\n\n"
            + bloco(
                f"## O que muda\n\nTraz para o `develop` os commits da release {versao}, que já estão no `main`: "
                "a versão nova, o registo de alterações e o README.\n\nCloses #N",
                "markdown",
            )
            + "\n\n**e)** Na coluna da direita, escolhe:\n\n"
            f"- **Reviewers:** {u['revisor']} (no GitHub, `{config['utilizadores'][u['revisor']]}`)\n"
            "- **Assignees:** tu\n"
            "- **Labels:** `tarefa`\n"
            f"- **Milestone:** `{u['milestone']}`\n\n"
            "**f)** Clica em **Create pull request**.",
        ),
        passo_avisar(f"o pull request que leva a release {versao} para o `develop` está aberto", ctx["seguinte"]),
        passo_arrumar(u, u["revisor"]),
        (
            "Fecha a milestone da fase",
            f"Faz este passo depois de {u['revisor']} juntar o último pull request. Nessa altura a issue da release "
            "já está fechada, e a milestone fica com todas as issues fechadas.\n\n"
            f"**a)** Abre {b}/milestones\n\n"
            f"**b)** Na linha `{u['milestone']}`, confirma que a barra está a 100% e clica em **Close**.\n\n"
            "Se a barra não estiver a 100%, clica no nome da milestone para ver que issues estão abertas. Uma issue "
            "fica aberta quando o pull request dela foi junto sem `Closes #número`. Para a fechar à mão, abre a issue, "
            "escreve na caixa de comentário `Resolvida pelo pull request #N` (com o número do pull request) e clica em "
            "**Close with comment**. Depois volta a este passo.",
        ),
    ]


def vez_release_juntar(vez: dict, ctx: dict) -> list[tuple[str, str]]:
    """Release, quarta parte: quem revê junta o ``main`` ao ``develop``."""
    u, config = vez["unidade"], ctx["config"]
    publicar = ctx["anterior"]
    return [
        (
            "Aprova o pull request que leva a release para o develop",
            f"Faz este passo quando {u['quem']} te avisar.\n\n"
            f"**a)** Abre {config['repo_b']}/pulls e clica em **Juntar a release {u['versao']} ao develop**.\n\n"
            "**b)** Confirma que na descrição está `Closes #` seguido do número da issue da release, e não `#N`. "
            f"Se estiver `#N`, pede a {u['quem']} para editar a descrição antes de juntares.\n\n"
            "**c)** No separador **Files changed**, confirma que as alterações são as da release: o número da versão, "
            "o `CHANGELOG.md` e o `README.md`.\n\n"
            "**d)** Clica em **Review changes**, escolhe **Approve** e clica em **Submit review**.",
        ),
        passo_merge("develop", False, " A issue da release fica fechada sozinha."),
        passo_atualizar_e_verificar(u, config, None),
        (
            "Avisa o grupo",
            f"Diz a {u['quem']} que a release está no `develop` e que já pode arrumar o computador "
            f"(passo {publicar['ultimo']} da [página de {u['quem']}]({pagina(u['quem'])})).\n\n"
            + texto_seguinte(vez["pessoa"], ctx["seguinte"]),
        ),
    ]


def vez_extra(vez: dict, ctx: dict) -> list[tuple[str, str]]:
    """Passos adicionais de uma pessoa, escritos à mão."""
    return vez["passos"]


def descricao_vez(vez: dict) -> str:
    """Descrição curta de uma vez, para as tabelas de resumo."""
    if vez["papel"] == "extra":
        return "; ".join(titulo for titulo, _ in vez["passos"])
    u = vez["unidade"]
    descricoes = {
        "autor": f"Fazer a unidade {u['id']} — {u['titulo']}",
        "revisor": f"Rever e juntar a unidade {u['id']} (de {u['quem']})",
        "release-preparar": f"Preparar a release {u.get('versao', '')}",
        "release-rever": f"Rever a release {u.get('versao', '')} e juntá-la ao main",
        "release-publicar": f"Publicar a release {u.get('versao', '')} e pedir o regresso ao develop",
        "release-juntar": f"Juntar a release {u.get('versao', '')} ao develop",
    }
    return descricoes[vez["papel"]]


def titulo_vez(vez: dict) -> str:
    """Título e frase de abertura da secção de uma vez, na página da pessoa."""
    if vez["papel"] == "extra":
        return "## Outras tarefas desta fase\n"
    u = vez["unidade"]
    if vez["papel"] in ("autor", "release-preparar"):
        return f"## {descricao_vez(vez)}\n\n{u['resumo']}\n"
    if vez["papel"] == "revisor":
        return (
            f"## Rever e juntar a unidade {u['id']} — {u['titulo']}\n\n"
            f"Quem fez: {u['quem']}. Tu confirmas que funciona e juntas o trabalho ao `develop`.\n"
        )
    if vez["papel"] == "release-rever":
        return (
            f"## {descricao_vez(vez)}\n\n"
            f"Quem fez: {u['quem']}. Tu confirmas que a versão está pronta e juntas o ramo da release ao `main`.\n"
        )
    if vez["papel"] == "release-publicar":
        return (
            f"## {descricao_vez(vez)}\n\n"
            "Com a release no `main`, falta marcá-la com uma tag e levar os commits dela de volta ao `develop`.\n"
        )
    return f"## {descricao_vez(vez)}\n\nÉ o último pull request da fase.\n"


FUNCOES = {
    "autor": vez_autor,
    "revisor": vez_revisor,
    "release-preparar": vez_release_preparar,
    "release-rever": vez_release_rever,
    "release-publicar": vez_release_publicar,
    "release-juntar": vez_release_juntar,
    "extra": vez_extra,
}


# Passos juntos quando a fase tem "compacto: sim": por cada papel, os grupos de
# passos seguidos (pelos índices) e o título do passo que os junta. None mantém
# o título do único passo do grupo.
GRUPOS_COMPACTOS = {
    "autor": [
        ((0, 1), "Confirma que podes começar e cria a issue"),
        ((2,), None),
        ((3, 4), "Copia, grava e confirma que ficou igual ao original"),
        ((5,), None),
        ((6, 7, 8), "Envia o ramo, abre o pull request e avisa"),
        ((9,), None),
    ],
    "revisor": [
        ((0, 1), "Abre o pull request e lê as alterações"),
        ((2,), None),
        ((3, 4), "Aprova e junta o pull request ao develop"),
        ((5, 6), "Atualiza o teu computador e avisa o grupo"),
    ],
    "release-preparar": [
        ((0, 1), "Confirma que podes começar e cria a issue"),
        ((2,), None),
        ((3, 4), "Copia, grava e confirma que ficou igual ao original"),
        ((5,), None),
        ((6, 7, 8), "Envia o ramo, abre o pull request e avisa"),
    ],
    "release-rever": [
        ((0, 1), "Abre o pull request e lê as alterações"),
        ((2,), None),
        ((3, 4, 5), "Aprova e junta o pull request ao main"),
        ((6, 7), "Arruma o teu computador e avisa"),
    ],
    "release-publicar": [
        ((0, 1), "Confirma o main e publica a release"),
        ((2, 3), "Abre o pull request que leva a release para o develop e avisa"),
        ((4, 5), "Quando a release estiver no develop, arruma o teu computador e fecha a milestone"),
    ],
    "release-juntar": [
        ((0, 1), "Aprova e junta o pull request ao develop"),
        ((2, 3), "Atualiza o teu computador e avisa o grupo"),
    ],
}


def compactar(papel: str, lista: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """Junta passos seguidos num só, com um subtítulo por cada parte."""
    grupos = GRUPOS_COMPACTOS.get(papel)
    if grupos is None:
        return lista
    if sorted(i for indices, _ in grupos for i in indices) != list(range(len(lista))):
        raise SystemExit(f"Os grupos compactos de '{papel}' não cobrem os {len(lista)} passos.")
    juntos = []
    for indices, titulo in grupos:
        if len(indices) == 1:
            juntos.append(lista[indices[0]])
            continue
        corpo = "\n\n".join(f"#### {lista[i][0]}\n\n{lista[i][1]}" for i in indices)
        juntos.append((titulo, corpo.replace("Não avances para o passo seguinte.", "Não continues.")))
    return juntos


def planear_vezes(fase: dict, config: dict) -> list[dict]:
    """Calcula a ordem das vezes, os passos de cada uma e os seus números.

    Os textos de uma vez referem os números dos passos de outras vezes, que
    só se sabem depois de contar os passos todos. Por isso os passos são
    gerados duas vezes: a primeira para os contar, a segunda já com os
    números certos.
    """
    vezes = []
    for unidade in fase["unidades"]:
        if unidade["tipo"] == "release":
            papeis = [
                ("release-preparar", unidade["quem"]),
                ("release-rever", unidade["revisor"]),
                ("release-publicar", unidade["quem"]),
                ("release-juntar", unidade["revisor"]),
            ]
        else:
            papeis = [("autor", unidade["quem"]), ("revisor", unidade["revisor"])]
        for papel, pessoa in papeis:
            vezes.append({"pessoa": pessoa, "papel": papel, "unidade": unidade, "primeiro": 0, "ultimo": 0})
    encadeadas = list(vezes)
    for pessoa in config["membros"]:
        extras = fase["extras"].get(sem_acentos(pessoa), [])
        if extras:
            vezes.append(
                {
                    "pessoa": pessoa,
                    "papel": "extra",
                    "passos": extras,
                    "quando_extra": fase["extras_quando"].get(sem_acentos(pessoa)),
                    "primeiro": 0,
                    "ultimo": 0,
                }
            )

    for _ in range(2):
        proximo = {pessoa: 1 for pessoa in config["membros"]}
        for vez in vezes:
            ctx = {"config": config, "anterior": None, "seguinte": None, "unidade_anterior": None}
            if vez in encadeadas:
                indice = encadeadas.index(vez)
                ctx["anterior"] = encadeadas[indice - 1] if indice > 0 else None
                ctx["seguinte"] = encadeadas[indice + 1] if indice + 1 < len(encadeadas) else None
                posicao = fase["unidades"].index(vez["unidade"])
                ctx["unidade_anterior"] = fase["unidades"][posicao - 1] if posicao > 0 else None
            vez["lista"] = FUNCOES[vez["papel"]](vez, ctx)
            if fase.get("compacto") == "sim":
                vez["lista"] = compactar(vez["papel"], vez["lista"])
            vez["primeiro"] = proximo[vez["pessoa"]]
            vez["ultimo"] = vez["primeiro"] + len(vez["lista"]) - 1
            proximo[vez["pessoa"]] = vez["ultimo"] + 1
            if vez["papel"] == "extra":
                vez["quando"] = vez["quando_extra"] or "Em qualquer altura durante a fase"
            elif ctx["anterior"] is None:
                vez["quando"] = "No início da fase"
            elif ctx["anterior"]["pessoa"] == vez["pessoa"]:
                vez["quando"] = "A seguir ao teu passo anterior"
            else:
                vez["quando"] = f"Quando {ctx['anterior']['pessoa']} avisar"
    return vezes


# --------------------------------------------------------------------------
# Montagem das páginas
# --------------------------------------------------------------------------


def carregar_fase(pasta: Path) -> dict:
    """Lê os ficheiros de uma fase e junta-lhes os dados do Git."""
    cabecalho, seccoes = ler_ficheiro(pasta / "fase.md")
    fase = {**cabecalho, **dict(seccoes), "pasta": pasta.name, "unidades": [], "extras": {}, "extras_quando": {}}
    for ficheiro in sorted(pasta.glob("[0-9]*.md")):
        cabecalho, seccoes = ler_ficheiro(ficheiro)
        unidade = {"tipo": "tarefa", **cabecalho, **dict(seccoes), "fase": fase["numero"], "nome_fase": fase["titulo"]}
        unidade["commits"] = commits_do_ramo(unidade["ramo"])
        fase["unidades"].append(unidade)
    for ficheiro in sorted(pasta.glob("extra-*.md")):
        cabecalho_extra, seccoes = ler_ficheiro(ficheiro)
        pessoa = ficheiro.stem.removeprefix("extra-")
        fase["extras"][pessoa] = [(nome.removeprefix("passo:").strip(), texto) for nome, texto in seccoes]
        fase["extras_quando"][pessoa] = cabecalho_extra.get("quando")
    return fase


def exportar_ficheiros(fase: dict, destino: Path, config: dict) -> None:
    """Escreve os ficheiros de cada commit em pastas e o manifesto da fase."""
    pasta = destino / "ficheiros"
    if pasta.exists():
        shutil.rmtree(pasta)
    manifesto = {"fase": int(fase["numero"]), "repo_oficial": config["pasta_oficial"], "unidades": []}
    for u in fase["unidades"]:
        entrada = {"id": u["id"], "titulo": u["titulo"], "ramo": u["ramo"], "commits": []}
        for numero, c in enumerate(u["commits"], start=1):
            for caminho in c["ficheiros"]:
                dados = git_bytes("show", f"{c['sha']}:{caminho}")
                if fim_de_linha_crlf(caminho):
                    dados = dados.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
                ficheiro = pasta / u["id"] / f"commit-{numero}" / caminho
                ficheiro.parent.mkdir(parents=True, exist_ok=True)
                ficheiro.write_bytes(dados)
            entrada["commits"].append(
                {
                    "numero": numero,
                    "mensagem": c["mensagem"],
                    "ficheiros": c["ficheiros"],
                    "apagar": c["apagar"],
                    "tree_antes": c["tree_antes"],
                    "tree_depois": c["tree_depois"],
                }
            )
        finais = {}
        for linha in git("ls-tree", "-r", u["commits"][-1]["sha"]).splitlines():
            dados_linha, caminho = linha.split("\t", 1)
            finais[caminho] = dados_linha.split()[2]
        entrada["ficheiros_finais"] = finais
        manifesto["unidades"].append(entrada)
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "manifesto.json").write_text(
        json.dumps(manifesto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )


def preencher(texto: str, config: dict) -> str:
    """Substitui os marcadores comuns por valores da configuração."""
    valores = {
        "{{REPO_A}}": config["repo_a"],
        "{{REPO_B}}": config["repo_b"],
        "{{PASTA_OFICIAL}}": config["pasta_oficial"],
        "{{PASTA_TRABALHO}}": config["pasta_trabalho"],
        "{{DONO}}": config["dono"],
    }
    for marcador, valor in valores.items():
        texto = texto.replace(marcador, valor)
    return texto


def gerar_pagina_pessoa(pessoa: str, fase: dict, vezes: list[dict], config: dict) -> str:
    """Gera a página passo a passo de uma pessoa."""
    oficial, trabalho = config["pasta_oficial"], config["pasta_trabalho"]
    minhas = [v for v in vezes if v["pessoa"] == pessoa]
    partes = [
        f"# Fase {fase['numero']} — Passo a passo de {pessoa}\n",
        f"Esta página tem tudo o que **{pessoa}** faz na Fase {fase['numero']} ({fase['titulo']}), por ordem. "
        "Cada passo diz o que fazer, onde, e o que deves ver no fim. "
        "Não saltes passos e não avances se o resultado não for o esperado.\n",
        "## Antes de começares\n",
        "Tens duas pastas lado a lado no teu computador, criadas na [Preparação](../preparacao.md):\n",
        "| Pasta | O que é | O que fazes lá |\n|---|---|---|\n"
        f"| `{oficial}` | O repositório oficial, o que é avaliado | **Tudo.** Todos os comandos desta página são corridos dentro desta pasta |\n"
        f"| `{trabalho}` | O repositório de trabalho, com os ficheiros preparados e estas páginas | Nada. Só se lê e se copia de lá |\n",
        f"Abre o terminal dentro da pasta `{oficial}` e deixa-o lá até ao fim. "
        "Os comandos funcionam no terminal do VS Code, no PowerShell e no Git Bash.\n",
        f"Se algum termo não for claro, vê [O que é o quê]({config.get('conceitos', '../conceitos.md')}). "
        "A ordem geral da fase está na [página da fase](README.md).\n",
        "## Os teus passos\n",
        "| Passos | O que fazes | Quando |\n|---|---|---|",
    ]
    for vez in minhas:
        intervalo = f"{vez['primeiro']} a {vez['ultimo']}" if vez["ultimo"] > vez["primeiro"] else str(vez["primeiro"])
        partes[-1] += f"\n| {intervalo} | {descricao_vez(vez)} | {vez['quando']} |"
    partes[-1] += "\n"

    for vez in minhas:
        partes.append("---\n\n" + titulo_vez(vez))
        for numero, (titulo, corpo) in enumerate(vez["lista"], start=vez["primeiro"]):
            partes.append(f"### Passo {numero} — {titulo}\n\n{corpo}\n")

    explicadas = [v["unidade"] for v in minhas if v["papel"] in ("autor", "release-preparar")]
    if explicadas:
        partes.append(
            "---\n\n## O código que gravaste, explicado\n\n"
            "Os commits ficam em teu nome, por isso convém saberes explicar o que está neles. "
            "Lê com os ficheiros abertos ao lado.\n"
        )
        for u in explicadas:
            partes.append(f"### Unidade {u['id']} — {u['titulo']}\n\n{u['explicacao']}\n")
    return preencher("\n".join(partes), config)


def gerar_pagina_fase(fase: dict, vezes: list[dict], config: dict) -> str:
    """Gera a página de entrada de uma fase."""
    b, oficial, trabalho = config["repo_b"], config["pasta_oficial"], config["pasta_trabalho"]
    ultima = fase["unidades"][-1]
    partes = [
        f"# Fase {fase['numero']} — {fase['titulo']}\n",
        fase["entrega"] + "\n",
        "## Páginas de cada um\n",
        "Cada pessoa segue a sua página, do primeiro ao último passo.\n",
        "| Pessoa | Página |\n|---|---|",
    ]
    for pessoa in config["membros"]:
        partes[-1] += f"\n| {pessoa} | [{pagina(pessoa)}]({pagina(pessoa)}) |"
    partes.append(f"\nOs termos usados estão explicados em [O que é o quê]({config.get('conceitos', '../conceitos.md')}).\n")
    partes.append("## Ordem de trabalho\n")
    partes.append(
        "As unidades assentam umas nas outras, por isso o trabalho é feito à vez, por esta ordem. "
        "Cada linha só começa quando a anterior acabou.\n"
    )
    partes.append("| Vez | Quem | O que faz | Onde está explicado |\n|---|---|---|---|")
    numero = 0
    for vez in vezes:
        if vez["papel"] == "extra":
            continue
        numero += 1
        partes[-1] += (
            f"\n| {numero} | {vez['pessoa']} | {descricao_vez(vez)} | "
            f"[{pagina(vez['pessoa'])}]({pagina(vez['pessoa'])}), {passos_texto(vez)} |"
        )
    extras = [v for v in vezes if v["papel"] == "extra"]
    if extras:
        partes.append("\nTarefas que não dependem da ordem. Podem ser feitas enquanto se espera pela vez:\n")
        partes.append("| Quem | O que faz | Onde está explicado |\n|---|---|---|")
        for vez in extras:
            partes[-1] += (
                f"\n| {vez['pessoa']} | {descricao_vez(vez)} | "
                f"[{pagina(vez['pessoa'])}]({pagina(vez['pessoa'])}), {passos_texto(vez)} |"
            )

    partes.append("\n## Onde estão os ficheiros\n")
    partes.append(
        "Os ficheiros de cada commit estão na pasta [`ficheiros`](ficheiros/), uma subpasta por unidade "
        "e, dentro dela, uma por commit:\n"
    )
    arvore = [f"{config['ferramentas']}/fase-{fase['numero']}/ficheiros/"]
    for u in fase["unidades"]:
        arvore.append(f"  {u['id']}/    {u['titulo']}")
        for i, c in enumerate(u["commits"], start=1):
            arvore.append(f"    commit-{i}/    {c['mensagem']}")
    partes.append(bloco("\n".join(arvore), "text") + "\n")
    partes.append(
        f"O comando `python ../{config['ferramentas']}/copiar.py` copia uma dessas pastas para dentro do repositório oficial. "
        "Copiar a pasta à mão, com o Explorador de Ficheiros, dá o mesmo resultado.\n"
    )

    partes.append(
        "## Fecho da fase\n\n"
        "Quando todas as vezes estiverem feitas, uma pessoa qualquer confirma que o repositório oficial ficou "
        f"igual ao original. No terminal, dentro da pasta `{oficial}`:\n\n"
        + bloco(f"git switch develop\ngit pull\npython ../{config['ferramentas']}/verificar.py {ultima['id']}", "bash")
        + f"\n\nDeve aparecer `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade {ultima['id']}.`\n\n"
        + (fase.get("fecho") or (
            "Depois, confirma que tudo funciona:\n\n"
            + bloco("python -m pytest", "bash")
            + f"\n\nDeve terminar com `{fase.get('testes')} passed`.\n\n"
            + bloco("python -m sphinx -W -b html docs docs/_build/html", "bash")
            + "\n\nDeve terminar com `build succeeded.`\n\n"
            + bloco("python -m gestor_campanhas", "bash")
            + "\n\nDeve aparecer o menu inicial."
        ))
        + "\n"
    )
    partes.append("### Lista de verificação\n")
    lista = [linha.strip()[2:] for linha in fase.get("verificacao", "").splitlines() if linha.strip().startswith("- ")]
    lista += [
        f"Todos os pull requests da fase juntos, cada um aprovado por outra pessoa do grupo (ver {b}/pulls?q=is%3Apr+is%3Amerged)",
        f"`verificar.py {ultima['id']}` responde `Tudo certo`",
        config.get("verificacao_final", "Testes a passar e documentação gerada sem avisos"),
    ]
    partes.append("\n".join(f"- [ ] {item}" for item in lista) + "\n")
    if fase.get("ultima") == "sim":
        partes.append(
            "Quando estiver tudo, o trabalho está pronto para entregar. Fabio avisa o Claude, que confirma pela "
            "última vez que o repositório oficial ficou igual ao original, e conta os problemas que o grupo teve, "
            "para ficarem no registo das fases.\n"
        )
    else:
        partes.append(
            f"Quando estiver tudo, Fabio diz ao Claude **\"avança para a Fase {int(fase['numero']) + 1}\"** e conta os "
            "problemas que o grupo teve.\n"
        )
    if fase.get("trello"):
        partes.append("## Trello\n\n" + fase["trello"] + "\n")
    partes.append(
        "## Se algo correr mal\n\n"
        "| O que aconteceu | O que fazer |\n|---|---|\n"
        "| O `copiar.py` responde `ERRO` | Lê a mensagem: diz o que está mal e o que fazer. Os casos mais comuns são estar "
        "no ramo errado, ter um commit anterior por gravar, ou a unidade anterior ainda não estar junta ao `develop` |\n"
        f"| `can't open file ... copiar.py` | As duas pastas não estão lado a lado, ou o terminal não está dentro de `{oficial}`. "
        "Vê o passo A4 da Preparação |\n"
        "| O `copiar.py` diz que não existe a unidade | A pasta do repositório de trabalho está desatualizada. "
        f"Corre `git -C ../{trabalho} pull` e repete |\n"
        "| Enganei-me num commit e ainda não fiz `push` | Corre `git reset --hard develop` (o ramo volta a ficar igual ao "
        "`develop` e os commits que fizeste nele desaparecem) e recomeça no passo \"Copia e grava os commits\" |\n"
        "| O commit ficou com o nome ou o email errado e ainda não fiz `push` | Corrige o nome e o email (Preparação, passo A2) "
        "e corre `git commit --amend --reset-author --no-edit` |\n"
        "| `fatal: not a git repository` | O terminal não está na pasta do repositório. Usa `cd` para entrar nela |\n"
        "| O `git push` é recusado com `403` ou `Permission denied` | A tua conta não é colaboradora do repositório oficial, "
        "ou não aceitaste o convite (Preparação, passo A3) |\n"
        "| O `verificar.py` responde `ERRO` | Não avancem. Copiem a mensagem e passem-na a Fabio, para a enviar ao Claude |\n"
        "| Uma verificação automática fica com uma cruz vermelha | Clica em *Details* ao lado da verificação, copia o erro "
        "e passa-o a Fabio, para o enviar ao Claude |\n"
        "| O `python` não é reconhecido | Experimenta `py` em vez de `python` |\n"
    )
    return preencher("\n".join(partes), config)


def main() -> int:
    """Gera todas as páginas e as pastas de ficheiros."""
    global INTERNO, GUIAS, REPO
    if len(sys.argv) > 1:
        INTERNO = (GUIAS / sys.argv[1]).resolve()
        GUIAS = INTERNO.parent
    config = json.loads((INTERNO / "config.json").read_text(encoding="utf-8"))
    if "repo_codigo" in config:
        REPO = (INTERNO / config["repo_codigo"]).resolve()
    config["pasta_oficial"] = config["repo_b"].rstrip("/").rsplit("/", 1)[-1]
    config["pasta_trabalho"] = config["repo_a"].rstrip("/").rsplit("/", 1)[-1]
    config["ferramentas"] = "/".join(filter(None, [config["pasta_trabalho"], config.get("subpasta")]))

    escritos = []
    for modelo in sorted((INTERNO / "modelos").glob("*.md")):
        escritos.append((GUIAS / modelo.name, preencher(modelo.read_text(encoding="utf-8"), config)))

    for pasta in sorted((INTERNO / "fases").glob("fase-*")):
        cabecalho, _ = ler_ficheiro(pasta / "fase.md")
        if cabecalho.get("fechada") == "sim":
            print(f"fechada: {pasta.name} (não é gerada outra vez)")
            continue
        fase = carregar_fase(pasta)
        vezes = planear_vezes(fase, config)
        destino = GUIAS / pasta.name
        exportar_ficheiros(fase, destino, config)
        print(f"escrito: {pasta.name}/ficheiros ({sum(len(u['commits']) for u in fase['unidades'])} commits)")
        escritos.append((destino / "README.md", gerar_pagina_fase(fase, vezes, config)))
        for pessoa in config["membros"]:
            escritos.append((destino / pagina(pessoa), gerar_pagina_pessoa(pessoa, fase, vezes, config)))

    for caminho, texto in escritos:
        por_preencher = re.findall(r"\{\{[A-Z_:]+\}\}", texto)
        if por_preencher:
            raise SystemExit(f"{caminho}: marcadores por preencher: {sorted(set(por_preencher))}")
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(texto.rstrip("\n") + "\n", encoding="utf-8", newline="\n")
        print(f"escrito: {caminho.relative_to(GUIAS)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
