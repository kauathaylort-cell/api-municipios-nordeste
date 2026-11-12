
from flask import Flask, request, jsonify, Response
import json

app = Flask(__name__)

# ==========================================
# BASE DE DADOS EM MEMÓRIA
# ==========================================

municipios_nordeste_dataset = {
    "metadados": {
        "regiao": "Nordeste",
        "pais": "Brasil",
        "total_municipios": 2,
        "fonte_dados_populacao": "IBGE"
    },

    "municipios": {
        "Fortaleza": {
            "id_ibge": 2304400,
            "estado": "Ceará",
            "sigla_uf": "CE",
            "capital": True,
            "populacao_estimada": 2582360
        },

        "Salvador": {
            "id_ibge": 2927408,
            "estado": "Bahia",
            "sigla_uf": "BA",
            "capital": True,
            "populacao_estimada": 2559945
        }
    }
}


# ==========================================
# FUNÇÃO AUXILIAR
# ==========================================

def atualizar_total():
    """Atualiza a quantidade de municípios cadastrados."""
    municipios_nordeste_dataset["metadados"]["total_municipios"] = len(
        municipios_nordeste_dataset["municipios"]
    )


# ==========================================
# PÁGINA INICIAL
# ==========================================

@app.route("/", methods=["GET"])
def inicio():
    return """
    <h1>API de Municípios do Nordeste</h1>

    <h2>Operações disponíveis</h2>

    <ul>
        <li>GET /municipios - Listar municípios</li>
        <li>GET /municipios?uf=CE - Filtrar por estado</li>
        <li>GET /municipios/Fortaleza - Consultar município</li>
        <li>POST /municipios - Cadastrar município</li>
        <li>PATCH /municipios/Fortaleza - Atualizar município</li>
        <li>DELETE /municipios/Fortaleza - Excluir município</li>
    </ul>

    <h2>Download dos dados</h2>

    <a href="/municipios.json">
        Baixar todos os municípios em JSON
    </a>
    """


# ==========================================
# 1. LISTAR TODOS / FILTRAR POR ESTADO
# GET /municipios
# ==========================================

@app.route("/municipios", methods=["GET"])
def listar_municipios():

    municipios = municipios_nordeste_dataset["municipios"]

    # Obtém o parâmetro UF da URL
    uf = request.args.get("uf")

    # Se houver UF, filtra os municípios
    if uf:
        resultado = {}

        for nome, dados in municipios.items():
            if dados["sigla_uf"].upper() == uf.upper():
                resultado[nome] = dados

        return jsonify(resultado), 200

    # Caso não exista filtro, retorna todos
    return jsonify(municipios), 200


# ==========================================
# 2. CONSULTAR MUNICÍPIO POR NOME
# GET /municipios/<nome>
# ==========================================

@app.route("/municipios/<nome>", methods=["GET"])
def consultar_municipio(nome):

    municipios = municipios_nordeste_dataset["municipios"]

    # Busca diretamente pela chave
    if nome in municipios:
        return jsonify({
            nome: municipios[nome]
        }), 200

    return jsonify({
        "erro": "Município não encontrado."
    }), 404


# ==========================================
# 3. CADASTRAR NOVO MUNICÍPIO
# POST /municipios
# ==========================================

@app.route("/municipios", methods=["POST"])
def cadastrar_municipio():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Envie os dados em formato JSON."
        }), 400

    nome = dados.get("nome")

    if not isinstance(nome, str) or not nome.strip():
        return jsonify({
            "erro": "O campo nome é obrigatório."
        }), 400

    nome = nome.strip()

    municipios = municipios_nordeste_dataset["municipios"]

    # Verifica se o município já existe
    if nome in municipios:
        return jsonify({
            "erro": "Este município já está cadastrado."
        }), 409

    # Campos obrigatórios
    campos_obrigatorios = [
        "id_ibge",
        "estado",
        "sigla_uf",
        "capital",
        "populacao_estimada"
    ]

    for campo in campos_obrigatorios:
        if campo not in dados:
            return jsonify({
                "erro": f"O campo {campo} é obrigatório."
            }), 400

    # Cria o novo município no dicionário
    municipios[nome] = {
        "id_ibge": dados["id_ibge"],
        "estado": dados["estado"],
        "sigla_uf": dados["sigla_uf"],
        "capital": dados["capital"],
        "populacao_estimada": dados["populacao_estimada"]
    }

    atualizar_total()

    return jsonify({
        "mensagem": "Município cadastrado com sucesso!",
        "municipio": {
            nome: municipios[nome]
        }
    }), 201


# ==========================================
# 4. ATUALIZAR MUNICÍPIO
# PATCH /municipios/<nome>
# ==========================================

@app.route("/municipios/<nome>", methods=["PATCH"])
def atualizar_municipio(nome):

    municipios = municipios_nordeste_dataset["municipios"]

    # Verifica se o município existe
    if nome not in municipios:
        return jsonify({
            "erro": "Município não encontrado."
        }), 404

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict) or not dados:
        return jsonify({
            "erro": "Envie os dados para atualização em formato JSON."
        }), 400

    # Atualiza somente os campos enviados
    campos_permitidos = [
        "id_ibge",
        "estado",
        "sigla_uf",
        "capital",
        "populacao_estimada"
    ]

    for campo, valor in dados.items():
        if campo in campos_permitidos:
            municipios[nome][campo] = valor

    return jsonify({
        "mensagem": "Município atualizado com sucesso!",
        "municipio": {
            nome: municipios[nome]
        }
    }), 200


# ==========================================
# 5. EXCLUIR MUNICÍPIO
# DELETE /municipios/<nome>
# ==========================================

@app.route("/municipios/<nome>", methods=["DELETE"])
def excluir_municipio(nome):

    municipios = municipios_nordeste_dataset["municipios"]

    if nome not in municipios:
        return jsonify({
            "erro": "Município não encontrado."
        }), 404

    # Remove o município do dicionário
    del municipios[nome]

    atualizar_total()

    return jsonify({
        "mensagem": f"Município {nome} excluído com sucesso!"
    }), 200


# ==========================================
# 6. DOWNLOAD DOS MUNICÍPIOS EM JSON
# GET /municipios.json
# ==========================================

@app.route("/municipios.json", methods=["GET"])
def baixar_json():

    atualizar_total()

    conteudo = json.dumps(
        municipios_nordeste_dataset,
        ensure_ascii=False,
        indent=4
    )

    return Response(
        conteudo,
        mimetype="application/json",
        headers={
            "Content-Disposition":
                "attachment; filename=municipios_nordeste.json"
        }
    )


# ==========================================
# EXECUÇÃO DO SERVIDOR
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)
