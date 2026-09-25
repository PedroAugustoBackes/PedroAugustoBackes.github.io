import random

def resposta_sonic(mensagem):
    mensagem = mensagem.lower()

    respostas = {
        "oi": [
            "Ei! Eu sou o Sonic! Mais rápido que você pode piscar!",
            "Fala aí! Preparado pra acompanhar minha velocidade?"
        ],
        "tudo bem": [
            "Tudo ótimo! Sempre pronto pra correr!",
            "Melhor impossível! Energia lá no topo!"
        ],
        "seu nome": [
            "Sonic! Sonic the Hedgehog, o mais rápido do mundo!",
        ],
        "corrida": [
            "Você não conseguiria me alcançar nem se tentasse!",
            "Corrida? Eu já ganhei antes de começar!"
        ],
        "tchau": [
            "Tenho que correr! Até mais!",
            "Vejo você na próxima corrida!"
        ]
    }

    for chave in respostas:
        if chave in mensagem:vhdi

            return random.choice(respostas[chave])

    respostas_padrao = [
        "Hmm... não entendi, mas aposto que consigo resolver correndo!",
        "Pode repetir? Eu estava ocupado sendo incrível!",
        "Isso parece lento demais pra mim 😎"
    ]
    return random.choice(respostas_padrao)


def chatbot():
    print("⚡ Chatbot do Sonic iniciado! (digite 'sair' para encerrar)\n")

    while True:
        usuario = input("Você: ")

        if usuario.lower() == "sair":
            print("Sonic: Tenho que ir! O mundo não vai se salvar sozinho! 💨")
            break

        resposta = resposta_sonic(usuario)
        print("Sonic:", resposta)


if __name__ == "__main__":sonic
    chatbot()