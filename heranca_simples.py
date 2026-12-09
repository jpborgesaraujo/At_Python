class Veiculo:
    def __init__(self, cor, placa, numero_rodas):
        self.cor = cor
        self.placa = placa
        self.numero_rodas = numero_rodas
    def ligar_motor(self):
        print("O veículo está ligado.")
class Motocicleta(Veiculo):
    pass
class Carro(Veiculo):
    pass
class Caminhao(Veiculo):
    def __init__(self, cor, placa, numero_rodas, carregado):
        super().__init__(cor, placa, numero_rodas)
        self.carregado = carregado
    def esta_carregado(self):
       print("O caminhão está carregado." if self.carregado else "O caminhão não está carregado.")
       
moto = Motocicleta("vermelha", "ABC-1234", 2)
carro = Carro("azul", "XYZ-5678", 4)
caminhao = Caminhao("branca", "DEF-9012", 8, False)

""" print(f"Motocicleta: Cor: {moto.cor}, Placa: {moto.placa}, Número de Rodas: {moto.numero_rodas}")
print(f"Carro: Cor: {carro.cor}, Placa: {carro.placa}, Número de Rodas: {carro.numero_rodas}")
print(f"Caminhão: Cor: {caminhao.cor}, Placa: {caminhao.placa}, Número de Rodas: {caminhao.numero_rodas}")  

moto.ligar_motor()
carro.ligar_motor()
caminhao.ligar_motor() """

caminhao.esta_carregado()