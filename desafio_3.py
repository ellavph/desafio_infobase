import os
from pathlib import Path

def validar_arquivo(path):
    if path is None:
        return {'success': False, 'error': 'Informe uma path válida'}

    ext = Path(path).suffix.lower()
    if ext not in '.txt':
        return {'success': False, 'error': f'O arquivo tem que ser no formato .txt'}

    if not os.path.exists(path):
        return {'success': False, 'error': 'Arquivo não encontrado'}

    return {'success': True, 'error': ''}

def arquivo_to_list(path=None):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            linhas = file.readlines()
        return {'success': True, 'error': '', 'data': linhas}
    except Exception as e:
        return {'success': False, 'error': str(e), 'data': []}

def validar_numeros(lista):
    for idx, n in enumerate(lista, start=1):
        try:
            float(n.strip())
        except ValueError:
            return {'success': False, 'error': f'Erro na linha {idx}: "{n.strip()}" não é um número válido.'}

    return {'success': True, 'error': '', 'data': [float(n.strip()) for n in lista]}

def desafio():
    path = 'desafio_3.txt'
    response = validar_arquivo(path=path)
    if response.get('success') is False:
        print(response.get('error'))
        return

    response = arquivo_to_list(path=path)
    if response.get('success') is False:
        print(response.get('error'))
        return

    lista_numeros = response.get('data')
    response = validar_numeros(lista_numeros)

    if response.get('success') is False:
        print(response.get('error'))
        return
    lista_numeros = response.get('data')
    print(*sorted(set(lista_numeros))[:10])

desafio()