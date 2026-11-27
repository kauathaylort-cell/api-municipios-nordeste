"""
Atividade Prática 01: Municípios do Nordeste
Gerenciamento de Municípios (Base em Memória) com Flask.

Os dados ficam em um dicionário Python na memória de execução.
Ao reiniciar o servidor, os dados voltam ao estado inicial.
"""
import json

from flask import Flask, Response, jsonify, render_template, request

app = Flask(__name__)
app.json.ensure_ascii = False          # mantém acentos no JSON
app.json.sort_keys = False             # mantém a ordem de inserção

# ---------------------------------------------------------------------------
# BASE INICIAL DE DADOS (30 municípios do Nordeste)
# ---------------------------------------------------------------------------
municipios_nordeste_dataset = {
    "metadados": {
        "regiao": "Nordeste",
        "pais": "Brasil",
        "total_municipios": 30,
        "fonte_dados_populacao": "IBGE",
    },
    "municipios": {
        "Fortaleza": {
            "id_ibge": 2304400,
            "estado": "Ceará",
            "sigla_uf": "CE",
            "capital": True,
            "populacao_estimada": 2582360,
        },
        "Salvador": {
            "id_ibge": 2927408,
            "estado": "Bahia",
            "sigla_uf": "BA",
            "capital": True,
            "populacao_estimada": 2559945,
        },
        "São Luís": {
            "id_ibge": 2111300,
            "estado": "Maranhão",
            "sigla_uf": "MA",
            "capital": True,
            "populacao_estimada": 1037775,
        },
        "Teresina": {
            "id_ibge": 2211001,
            "estado": "Piauí",
            "sigla_uf": "PI",
            "capital": True,
            "populacao_estimada": 866300,
        },
        "Natal": {
            "id_ibge": 2408102,
            "estado": "Rio Grande do Norte",
            "sigla_uf": "RN",
            "capital": True,
            "populacao_estimada": 751300,
        },
        "João Pessoa": {
            "id_ibge": 2507507,
            "estado": "Paraíba",
            "sigla_uf": "PB",
            "capital": True,
            "populacao_estimada": 833932,
        },
        "Recife": {
            "id_ibge": 2611606,
            "estado": "Pernambuco",
            "sigla_uf": "PE",
            "capital": True,
            "populacao_estimada": 1488920,
        },
        "Maceió": {
            "id_ibge": 2704302,
            "estado": "Alagoas",
            "sigla_uf": "AL",
            "capital": True,
            "populacao_estimada": 957916,
        },
        "Aracaju": {
            "id_ibge": 2800308,
            "estado": "Sergipe",
            "sigla_uf": "SE",
            "capital": True,
            "populacao_estimada": 602757,
        },
        "Feira de Santana": {
            "id_ibge": 2910800,
            "estado": "Bahia",
            "sigla_uf": "BA",
            "capital": False,
            "populacao_estimada": 616272,
        },
        "Vitória da Conquista": {
            "id_ibge": 2933307,
            "estado": "Bahia",
            "sigla_uf": "BA",
            "capital": False,
            "populacao_estimada": 370879,
        },
        "Camaçari": {
            "id_ibge": 2905701,
            "estado": "Bahia",
            "sigla_uf": "BA",
            "capital": False,
            "populacao_estimada": 300372,
        },
        "Juazeiro": {
            "id_ibge": 2918407,
            "estado": "Bahia",
            "sigla_uf": "BA",
            "capital": False,
            "populacao_estimada": 237821,
        },
        "Ilhéus": {
            "id_ibge": 2913606,
            "estado": "Bahia",
            "sigla_uf": "BA",
            "capital": False,
            "populacao_estimada": 178649,
        },
        "Caucaia": {
            "id_ibge": 2303709,
            "estado": "Ceará",
            "sigla_uf": "CE",
            "capital": False,
            "populacao_estimada": 355679,
        },
        "Juazeiro do Norte": {
            "id_ibge": 2307304,
            "estado": "Ceará",
            "sigla_uf": "CE",
            "capital": False,
            "populacao_estimada": 286120,
        },
        "Maracanaú": {
            "id_ibge": 2307650,
            "estado": "Ceará",
            "sigla_uf": "CE",
            "capital": False,
            "populacao_estimada": 234392,
        },
        "Sobral": {
            "id_ibge": 2312908,
            "estado": "Ceará",
            "sigla_uf": "CE",
            "capital": False,
            "populacao_estimada": 203023,
        },
        "Olinda": {
            "id_ibge": 2609600,
            "estado": "Pernambuco",
            "sigla_uf": "PE",
            "capital": False,
            "populacao_estimada": 349976,
        },
        "Jaboatão dos Guararapes": {
            "id_ibge": 2607901,
            "estado": "Pernambuco",
            "sigla_uf": "PE",
            "capital": False,
            "populacao_estimada": 643759,
        },
        "Caruaru": {
            "id_ibge": 2604106,
            "estado": "Pernambuco",
            "sigla_uf": "PE",
            "capital": False,
            "populacao_estimada": 378052,
        },
        "Petrolina": {
            "id_ibge": 2611101,
            "estado": "Pernambuco",
            "sigla_uf": "PE",
            "capital": False,
            "populacao_estimada": 386786,
        },
        "Paulista": {
            "id_ibge": 2610707,
            "estado": "Pernambuco",
            "sigla_uf": "PE",
            "capital": False,
            "populacao_estimada": 342167,
        },
        "Campina Grande": {
            "id_ibge": 2504009,
            "estado": "Paraíba",
            "sigla_uf": "PB",
            "capital": False,
            "populacao_estimada": 419379,
        },
        "Santa Rita": {
            "id_ibge": 2513703,
            "estado": "Paraíba",
            "sigla_uf": "PB",
            "capital": False,
            "populacao_estimada": 149000,
        },
        "Mossoró": {
            "id_ibge": 2408003,
            "estado": "Rio Grande do Norte",
            "sigla_uf": "RN",
            "capital": False,
            "populacao_estimada": 264577,
        },
        "Parnamirim": {
            "id_ibge": 2403251,
            "estado": "Rio Grande do Norte",
            "sigla_uf": "RN",
            "capital": False,
            "populacao_estimada": 252716,
        },
        "Imperatriz": {
            "id_ibge": 2105302,
            "estado": "Maranhão",
            "sigla_uf": "MA",
            "capital": False,
            "populacao_estimada": 273110,
        },
        "Parnaíba": {
            "id_ibge": 2207702,
            "estado": "Piauí",
            "sigla_uf": "PI",
            "capital": False,
            "populacao_estimada": 162159,
        },
        "Arapiraca": {
            "id_ibge": 2700300,
            "estado": "Alagoas",
            "sigla_uf": "AL",
            "capital": False,
            "populacao_estimada": 234309,
        },
    },
}

CAMPOS_OBRIGATORIOS = ("id_ibge", "estado", "sigla_uf", "populacao_estimada")


# ---------------------------------------------------------------------------
# FUNÇÕES AUXILIARES
# ---------------------------------------------------------------------------
def municipios():
    return municipios_nordeste_dataset["municipios"]


def atualizar_total():
    """Mantém o campo total_municipios coerente com o dicionário."""
    municipios_nordeste_dataset["metadados"]["total_municipios"] = len(municipios())


def achar_chave(nome):
    """Procura o município pela chave (sem diferenciar maiúsculas/minúsculas)."""
    nome = (nome or "").strip()
    if nome in municipios():
        return nome
    for chave in municipios():
        if chave.lower() == nome.lower():
            return chave
    return None


def to_bool(valor):
    if isinstance(valor, str):
        return valor.strip().lower() in ("true", "1", "sim", "on", "yes")
    return bool(valor)


def validar_campos(dados, parcial=False):
    """Valida/converte os campos. Retorna (dados_limpos, erro)."""
    limpos = {}
    if not parcial:
        faltando = [c for c in CAMPOS_OBRIGATORIOS if c not in dados or dados[c] in ("", None)]
        if faltando:
            return None, f"Campos obrigatórios ausentes: {', '.join(faltando)}"

    try:
        if "id_ibge" in dados:
            limpos["id_ibge"] = int(dados["id_ibge"])
        if "populacao_estimada" in dados:
            limpos["populacao_estimada"] = int(dados["populacao_estimada"])
    except (TypeError, ValueError):
        return None, "id_ibge e populacao_estimada devem ser números inteiros."

    if "estado" in dados:
        estado = str(dados["estado"]).strip()
        if not estado:
            return None, "O campo estado não pode ficar vazio."
        limpos["estado"] = estado
    if "sigla_uf" in dados:
        uf = str(dados["sigla_uf"]).strip().upper()
        if len(uf) != 2:
            return None, "sigla_uf deve ter 2 letras (ex.: CE)."
        limpos["sigla_uf"] = uf
    if "capital" in dados:
        limpos["capital"] = to_bool(dados["capital"])
    elif not parcial:
        limpos["capital"] = False
    return limpos, None


# ---------------------------------------------------------------------------
# PÁGINA (interface web)
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    atualizar_total()
    return render_template("index.html")


@app.route("/metadados", methods=["GET"])
def get_metadados():
    atualizar_total()
    return jsonify(municipios_nordeste_dataset["metadados"])


# ---------------------------------------------------------------------------
# API REST
# ---------------------------------------------------------------------------
@app.route("/municipios", methods=["GET"])
def listar_municipios():
    """Lista todos ou filtra por UF (?uf=CE)."""
    uf = request.args.get("uf")
    if uf:
        uf = uf.strip().upper()
        filtrados = {}
        for nome, dados in municipios().items():
            if dados["sigla_uf"] == uf:
                filtrados[nome] = dados
        return jsonify(filtrados)
    return jsonify(municipios())


@app.route("/municipios/<nome>", methods=["GET"])
def consultar_municipio(nome):
    chave = achar_chave(nome)
    if chave is None:
        return jsonify({"erro": f"Município '{nome}' não encontrado."}), 404
    return jsonify({chave: municipios()[chave]})


@app.route("/municipios", methods=["POST"])
def cadastrar_municipio():
    corpo = request.get_json(silent=True)
    if not isinstance(corpo, dict):
        return jsonify({"erro": "Envie um JSON válido no corpo da requisição."}), 400

    nome = str(corpo.get("nome", "")).strip()
    if not nome:
        return jsonify({"erro": "O campo 'nome' é obrigatório."}), 400
    if achar_chave(nome) is not None:
        return jsonify({"erro": f"Município '{nome}' já está cadastrado."}), 409

    dados, erro = validar_campos(corpo)
    if erro:
        return jsonify({"erro": erro}), 400

    municipios()[nome] = {
        "id_ibge": dados["id_ibge"],
        "estado": dados["estado"],
        "sigla_uf": dados["sigla_uf"],
        "capital": dados["capital"],
        "populacao_estimada": dados["populacao_estimada"],
    }
    atualizar_total()
    return jsonify({"mensagem": "Município cadastrado com sucesso.", nome: municipios()[nome]}), 201


@app.route("/municipios/<nome>", methods=["PATCH"])
def atualizar_municipio(nome):
    chave = achar_chave(nome)
    if chave is None:
        return jsonify({"erro": f"Município '{nome}' não encontrado."}), 404

    corpo = request.get_json(silent=True)
    if not isinstance(corpo, dict) or not corpo:
        return jsonify({"erro": "Envie um JSON com os campos a atualizar."}), 400

    dados, erro = validar_campos(corpo, parcial=True)
    if erro:
        return jsonify({"erro": erro}), 400

    municipios()[chave].update(dados)
    return jsonify({"mensagem": "Município atualizado com sucesso.", chave: municipios()[chave]})


@app.route("/municipios/<nome>", methods=["DELETE"])
def excluir_municipio(nome):
    chave = achar_chave(nome)
    if chave is None:
        return jsonify({"erro": f"Município '{nome}' não encontrado."}), 404
    removido = municipios().pop(chave)
    atualizar_total()
    return jsonify({"mensagem": f"Município '{chave}' removido com sucesso.", chave: removido})


@app.route("/download-json", methods=["GET"])
def download_json():
    """Baixa um arquivo JSON com todos os municípios do dicionário."""
    atualizar_total()
    conteudo = json.dumps(municipios_nordeste_dataset, ensure_ascii=False, indent=4)
    return Response(
        conteudo,
        mimetype="application/json",
        headers={"Content-Disposition": "attachment; filename=municipios_nordeste.json"},
    )


if __name__ == "__main__":
    # host 0.0.0.0 permite acesso pelo GitHub Codespaces
    app.run(host="0.0.0.0", port=5000, debug=True)