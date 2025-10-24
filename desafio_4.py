def validate_openers_closers(entrada):
    pares = {')': '(', '}': '{', ']': '['}
    tipo_abertura = '([{'
    tipo_fechamento = ')]}'

    lista = []

    for char in entrada:
        if char in tipo_abertura:
            lista.append(char)

        elif char in tipo_fechamento:
            if not lista or lista[-1] != pares[char]:
                return {'success': False}

            lista.pop()

    return {'success': len(lista) == 0}

entrada = input("Informe o valor a ser validado: ")
response = validate_openers_closers(entrada)
print(response.get('success'))