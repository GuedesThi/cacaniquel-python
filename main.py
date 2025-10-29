import random
import time

print('🎰 Bem-vindo ao Caça-Níquel Python 🎰')
input('\nPressione ENTER para girar os rolos...')

opcoes_roleta = ['🌟', '🐯', '💵', '🃏', '♥', '♦', '♠', '♣']

def animacao():
    print('\n🎰Girando...')

    # Segundos desde 1970 nesse exato momento
    tempo_inicial = time.time()
    duracao_maxima = 3
    
    # Para quando a diferença de segundos for maior ou igual que 3 segundos
    while (time.time() - tempo_inicial < duracao_maxima):

        # Gera valores aleatórios entre 0-7 para pegar os emojis
        random_x = random.randrange(0, len(opcoes_roleta) - 1, 1)
        random_y = random.randrange(0, len(opcoes_roleta) - 1, 1)
        random_z = random.randrange(0, len(opcoes_roleta) - 1, 1)

        # Como end='\r' não apaga a linha anterior, mas coloca a nova sobre ela, deve ter um espaço no começo
        # e no final para todas as linhas geradas terem o mesmo tamanho. Pois, se uma for maior e a próxima menor
        # a menor terá um elemento (lixo) da maior que veio antes
        print(f' {opcoes_roleta[random_x]} | {opcoes_roleta[random_y]} | {opcoes_roleta[random_z]} ', end='\r')
        
        # Para o programa por 1 milissegundo para ver lentamente a animação
        time.sleep(0.1)

    print(f' {opcoes_roleta[random_x]} | {opcoes_roleta[random_y]} | {opcoes_roleta[random_z]} ')

animacao()