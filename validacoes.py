def validar_despesa(dados):
    erros = []

    if not dados:
        erros.append("JSON inválido ou ausente")
        return erros

    if 'descricao' not in dados or not dados['descricao']:
        erros.append("Campo 'descricao' é obrigatório")

    if 'valor' not in dados or not isinstance(dados['valor'], (int, float)):
        erros.append("Campo 'valor' deve ser numérico")

    if 'data' not in dados or not dados['data']:
        erros.append("Campo 'data' é obrigatório")

    return erros
