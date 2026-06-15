import random
from repository import (
    inserir_equipe,
    inserir_fases,
    salvar_partida,
    salvar_campeonato,
    timeMenosGols,
    timeMaisGosl,
    partidas_por_fase,
    buscar_campeao,
    consultar_equipe,
    consultar_fase
)
from database import conectar

def criar_tabelas():
    """
    função inicial para criar as tabelas
    """
    conection = conectar()
    cursor = conection.cursor()

    with open("schema.sql", "r", encoding="utf-8") as arquivo:
        cursor.executescript(arquivo.read())

    conection.commit()
    conection.close()
    

def cadastrar_oitavas():
    """
    Funcao para inserir os 16 times que jogarao as oitavas
    """
    
    chaveamento = []
    confronto = 1

    for i in range(16):
        if i % 2 == 0:
            print(f"Confronto: {confronto}")
            confronto += 1

        time = input("TIME: ")
        chaveamento.append(time)

    return chaveamento

def iniciar_jogos(chaveamento):
    """
    Funcao para iniciar os jogos das oitavas
    ela adiciona perdedores a uma lista de 
    quem perdeu nas oitavas e tambem adiciona quem avancou 
    para uma lista de classificados nas oitavas
    """
    print("--------------------------")
    print("Iniciando Oitavas de Final")
    print("--------------------------")
    for i in range(0, len(chaveamento), 2):

        gols_time1 = random.randint(0, 5)
        gols_time2 = random.randint(0, 5)

        print(f"\n{chaveamento[i]} {gols_time1} x {gols_time2} {chaveamento[i+1]}")

        if gols_time1 > gols_time2:
            classificadosOitavas.append(chaveamento[i])
            perdeuNasOitavas.append(chaveamento[i+1])
            
            salvar_partida(
                "Oitavas",
                chaveamento[i],
                chaveamento[i+1],
                gols_time1,
                gols_time2,
                chaveamento[i]
            )

        elif gols_time2 > gols_time1:
            classificadosOitavas.append(chaveamento[i+1])
            perdeuNasOitavas.append(chaveamento[i])
            
            salvar_partida(
                "Oitavas",
                chaveamento[i],
                chaveamento[i+1],
                gols_time1,
                gols_time2,
                chaveamento[i+1]
            )

        else:
            print("Empate! Pênaltis!")
            
            vencedor = random.choice([i, i+1])
            print(f"Venceu nos penaltis {chaveamento[vencedor]}")

            classificadosOitavas.append(chaveamento[vencedor])
            
            salvar_partida(
                "Oitavas",
                chaveamento[i],
                chaveamento[i+1],
                gols_time1,
                gols_time2,
                chaveamento[vencedor]
            )

            if vencedor == i:
                perdeuNasOitavas.append(chaveamento[i+1])
            else:
                perdeuNasOitavas.append(chaveamento[i])

    return classificadosOitavas         

def quartas(classificadosOitavas):
    """
    Funcao para iniciar os jogos das quartas de final
    ela adiciona perdedores a uma lista de 
    quem perdeu nas quartas e tambem adiciona quem avancou 
    para uma lista de classificados nas quartas
    """
    print("--------------------------")
    print("Iniciando Quartas de Final")
    print("--------------------------")
    for i in range(0,len(classificadosOitavas),2):
        gols_time1 = random.randint(0, 5)
        gols_time2 = random.randint(0, 5)

        print(f"\n{classificadosOitavas[i]} {gols_time1} x {gols_time2} {classificadosOitavas[i+1]}")

        if gols_time1 > gols_time2:
            classificadosNasQuartas.append(classificadosOitavas[i])
            perdeuNasQuartas.append(classificadosOitavas[i+1])
            
            salvar_partida(
                "Quartas",
                classificadosOitavas[i],
                classificadosOitavas[i+1],
                gols_time1,
                gols_time2,
                classificadosOitavas[i]
            )

        elif gols_time2 > gols_time1:
            classificadosNasQuartas.append(classificadosOitavas[i+1])
            perdeuNasQuartas.append(classificadosOitavas[i])
         
            salvar_partida(
                "Quartas",
                classificadosOitavas[i],
                classificadosOitavas[i+1],
                gols_time1,
                gols_time2,
                classificadosOitavas[i+1]
            )

        else:
            print("Empate! Pênaltis!")
            
            vencedor = random.choice([i, i+1])
            print(f"Venceu nos penaltis {classificadosOitavas[vencedor]}")

            classificadosNasQuartas.append(classificadosOitavas[vencedor])

            salvar_partida(
                "Quartas",
                classificadosOitavas[i],
                classificadosOitavas[i+1],
                gols_time1,
                gols_time2,
                classificadosOitavas[vencedor]
            )

            if vencedor == i:
                perdeuNasQuartas.append(classificadosOitavas[i+1])
            else:
                perdeuNasQuartas.append(classificadosOitavas[i])

    return classificadosNasQuartas

def semi(classificadosNasQuartas):
    """
    Funcao para iniciar os jogos das semi final
    ela adiciona perdedores a uma lista de 
    quem perdeu na semi Final e tambem adiciona quem avancou 
    para uma lista de classificados na semi e tambem adiciona 
    os que venceram para a lista dos finalistas
    """
    print("---------------------")
    print("Iniciando Semi Final")
    print("---------------------")
    for i in range(0,len(classificadosNasQuartas),2):
        gols_time1 = random.randint(0, 5)
        gols_time2 = random.randint(0, 5)

        print(f"\n{classificadosNasQuartas[i]} {gols_time1} x {gols_time2} {classificadosNasQuartas[i+1]}")

        if gols_time1 > gols_time2:
            classificadosSemi.append(classificadosNasQuartas[i])
            final.append(classificadosNasQuartas[i])
            perdeuNaSemi.append(classificadosNasQuartas[i+1])
            salvar_partida(
                "Semi",
                classificadosNasQuartas[i],
                classificadosNasQuartas[i+1],
                gols_time1,
                gols_time2,
                classificadosNasQuartas[i]
            )

        elif gols_time2 > gols_time1:
            classificadosSemi.append(classificadosNasQuartas[i+1])
            final.append(classificadosNasQuartas[i+1])
            perdeuNaSemi.append(classificadosNasQuartas[i])
            
            salvar_partida(
                "Semi",
                classificadosNasQuartas[i],
                classificadosNasQuartas[i+1],
                gols_time1,
                gols_time2,
                classificadosNasQuartas[i+1]
            )
            
        else:
            print("\nEmpate! Pênaltis!")
            
            vencedor = random.choice([i, i+1])
            print(f"{classificadosNasQuartas[vencedor]} Venceu nos penaltis \n")

            classificadosSemi.append(classificadosNasQuartas[vencedor])
            final.append(classificadosNasQuartas[vencedor])
            
            salvar_partida(
                "Semi",
                classificadosNasQuartas[i],
                classificadosNasQuartas[i+1],
                gols_time1,
                gols_time2,
                classificadosNasQuartas[vencedor]
            )

            if vencedor == i:
                perdeuNaSemi.append(classificadosNasQuartas[i+1])
            else:
                perdeuNaSemi.append(classificadosNasQuartas[i])

    return classificadosSemi

def finalFunction(classificadosSemi):
    """
    Função da final.
    Define campeão e vice, salva a partida e o campeonato.
    """
    print("--------------------------")
    print("Iniciando Final")
    print("--------------------------")
    for i in range(0, len(classificadosSemi), 2):

        gols_time1 = random.randint(0, 5)
        gols_time2 = random.randint(0, 5)

        print(
            f"\n{classificadosSemi[i]} {gols_time1} x "
            f"{gols_time2} {classificadosSemi[i+1]}"
        )

        if gols_time1 > gols_time2:
            campeao = classificadosSemi[i]
            vice_campeao = classificadosSemi[i+1]

        elif gols_time2 > gols_time1:
            campeao = classificadosSemi[i+1]
            vice_campeao = classificadosSemi[i]

        else:
            print("Empate! Pênaltis!")

            vencedor_idx = random.choice([i, i + 1])

            campeao = classificadosSemi[vencedor_idx]

            if vencedor_idx == i:
                vice_campeao = classificadosSemi[i + 1]
            else:
                vice_campeao = classificadosSemi[i]

            print(f"Venceu nos pênaltis: {campeao}")

        ganhou.append(campeao)
        vice.append(vice_campeao)

        salvar_partida(
            "Final",
            classificadosSemi[i],
            classificadosSemi[i + 1],
            gols_time1,
            gols_time2,
            campeao
        )

        salvar_campeonato(
            campeao,
            vice_campeao
        )

        vencedor(ganhou)

    return ganhou, vice

def mensagemOitavas(classificadosOitavas):
    """
    mensagem para mostrar quem avançou para as quartas de final
    """
    print("\nClassificados nas Oitavas de Final: ")
    for i in range(len(classificadosOitavas)):
        print(f"{classificadosOitavas[i]}")
    print("")
    
def mensagemQuartas(classificadosNasQuartas):
    """
    mensagem para mostrar quem avançou para as semi final
    """
    print("\nClassificados nas Quartas de Final: ")
    for i in range(len(classificadosNasQuartas)):
        print(f"{classificadosNasQuartas[i]}")
    print("")
    
    
def mensagemFinal(final):
    """
    mensagem para mostrar quem avançou para a final
    """
    print("\nClassificados para jogar a Final: ")
    for i in range(len(final)):
        print(f"{final[i]}")
    print("")
    
def vencedor(ganhou):
    """
    mensagem para mostrar quem venceu a copa
    """
    print()
    print("*"*22)
    print(f"Ganhador: {ganhou}")
    print("*"*22)
    
def salvar_equipes(lista_equipes):
    """
    salva todas as equipes da lista na tabela equipes do banco de dados.
    """
    for equipe in lista_equipes:
        inserir_equipe(equipe)    
        
def mostrar_partidas_por_fase():
    """
    exibe a quantidade de partidas disputadas em cada fase da competição.
    """
    print("\nQuantidade de partidas por fase:")

    for fase, quantidade in partidas_por_fase():
        print(f"{fase}: {quantidade} partidas")
        
def relatorio_final():
    """
    Exibe as estatísticas finais do campeonato.
    """

    mostrar_partidas_por_fase()

    nome, gols = timeMaisGosl()
    print(f"\nTime goleador: {nome} - {gols} gols")

    nome, gols_sofridos = timeMenosGols()
    print(f"\nTime que sofreu menos gols: {nome} - {gols_sofridos} gols")
    
def mostrar_equipe():
    """
    mostra informações do time digitado pelo usuário
    """

    nome = input("Digite o nome da seleção: ")

    resultado = consultar_equipe(nome)

    if resultado:
        print(f"\nSeleção: {resultado[0]}")
        print(f"Partidas disputadas: {resultado[1]}")
    else:
        print("Seleção não encontrada.") 
        
def mostrar_fase():
    """
    Mostra os vencedores de uma fase.
    """

    fase = input(
        "Digite a fase (Oitavas, Quartas, Semi ou Final): "
    )

    resultado = consultar_fase(fase)

    if resultado:
        print(f"\nClassificados da fase {fase}:")

        for equipe, gols in resultado:
            print(f"{equipe} - {gols} gols na competição")

    else:
        print("Nenhum resultado encontrado.")   
    
def menu_consultas():
    """
    Função de menu simples, consome outras funções para fazer algumas consultas simples
    """
    while True:
        print("\n" + "=" * 30)
        print("      MENU DE CONSULTAS")
        print("=" * 30)
        print("1 - Seleção que marcou mais gols")
        print("2 - Seleção que sofreu menos gols")
        print("3 - Quantidade de partidas por fase")
        print("4 - Mostrar campeão")
        print("5 - Consultar Seleção")
        print("6 - Consultar fase")
        print("0 - Sair")
        print("=" * 30)

        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            nome, gols = timeMaisGosl()

            print("Seleção que marcou mais gols:")
            print(f"{nome} - {gols} gols")

        elif opcao == 2:
            nome, gols_sofridos = timeMenosGols()

            print("Seleção que sofreu menos gols:")
            print(f"{nome} - {gols_sofridos} gols sofridos")

        elif opcao == 3:
            mostrar_partidas_por_fase()

        elif opcao == 4:
            campeao = buscar_campeao()

            print("\nCampeão da Copa:")
            print(campeao[0])
            
        elif opcao == 5:
            mostrar_equipe()

        elif opcao == 6:
            mostrar_fase()
            
        elif opcao == 0:
            print("Encerrando sistema...")
            break
            
        else:
            print("Opção Inválida!")
            

        
    
# Programa Principal    
    
criar_tabelas()
inserir_fases()

perdeuNasQuartas = []
perdeuNasOitavas = []
perdeuNaSemi = []
classificadosSemi = []
final = []
ganhou= []
vice = []
classificadosOitavas = []
classificadosNasQuartas = []
chavemantoPreDefinido = [
    "Brasil", "Argentina", "França", "Alemanha",
    "Espanha", "Inglaterra", "Portugal", "Holanda",
    "Itália", "Uruguai", "Colombia", "México",
    "Estados Unidos", "Japão", "Marrocos", "Austrália"
]

op = input("Deseja inserir os confrontos das oitavas de final? ")

if op.upper() == "S":
    chaveamento = cadastrar_oitavas()
    salvar_equipes(chaveamento)
    iniciar_jogos(chaveamento)
    quartas(classificadosOitavas)
    semi(classificadosNasQuartas)
    finalFunction(classificadosSemi)
    
    relatorio_final()
    
    menu_consultas()
else:
    
    salvar_equipes(chavemantoPreDefinido)
    iniciar_jogos(chavemantoPreDefinido)
    mensagemOitavas(classificadosOitavas)
    quartas(classificadosOitavas)
    mensagemQuartas(classificadosNasQuartas)
    semi(classificadosNasQuartas)
    mensagemFinal(final)
    finalFunction(classificadosSemi)
    
    relatorio_final()
    
    menu_consultas()

  