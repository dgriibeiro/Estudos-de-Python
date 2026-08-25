nome = input('Olá, qual seu nome? ')

while True:
    # 1. Recalcula as letras do nome atual
    qntletras = 0
    for letra in nome:
        qntletras += 1

    # 2. Faz a pergunta de validação
    resposta = input('Seu nome é {}, certo? Responda com (y/n): '.format(nome)).strip().lower()

    if resposta == 'y':
        print('Ok,seu nome possui {} letras.'.format(qntletras))
        break  # Sai do loop porque o nome foi confirmado!

    elif resposta == 'n':
        nome = input('Ok, digite seu nome correto: ')
        # O loop começa do topo automaticamente com o novo nome!

    else:
        print('Tecla errada! Digite apenas y ou n. \n')
