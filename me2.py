class Veiculo:
    def mover(self):
        print("O veículo está se movendo.")

    def tipo(self):
        return "Veículo"


class Carro(Veiculo):
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def mostrar_info(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")

    def atualizar_ano(self, novo_ano):
        self.ano = novo_ano

    # 6. Sobrescreve mover
    def mover(self):
        print("O carro está se movendo.")

    # 9. Sobrescreve tipo
    def tipo(self):
        return "Carro"


# 7. Nova classe Moto
class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, tipo_moto):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.tipo_moto = tipo_moto  # ex: esportiva, touring

    # 8. Mostra o tipo da moto
    def mostrar_tipo(self):
        print(f"Tipo da moto: {self.tipo_moto}")

    # 9. Sobrescreve tipo
    def tipo(self):
        return "Moto"


# Testes
meu_carro = Carro("Toyota", "Corolla", 2020)
minha_moto = Moto("Honda", "CB 500", 2022, "esportiva")
veiculo = Veiculo()

meu_carro.mostrar_info()
meu_carro.mover()
minha_moto.mostrar_tipo()
minha_moto.mover()  # usa o mover herdado de Veiculo

# Polimorfismo: mesmo método, comportamentos diferentes
for v in [veiculo, meu_carro, minha_moto]:
    print(v.tipo())
