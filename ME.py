class Veiculo:
    def mover(self):
        print("O veículo está se movendo.")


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


# 3. Criar instância e chamar mostrar_info
meu_carro = Carro("Toyota", "Corolla", 2020)
meu_carro.mostrar_info()

# 4. Atualizar o ano
meu_carro.atualizar_ano(2023)
meu_carro.mostrar_info()

# 5. Usar o método mover
meu_carro.mover()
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

    def mover(self):
        print("O carro está se movendo.")

    def tipo(self):
        return "Carro"


class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, tipo_moto):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.tipo_moto = tipo_moto

    def mostrar_tipo(self):
        print(f"Tipo da moto: {self.tipo_moto}")

    def tipo(self):
        return "Moto"


# 10. Função que recebe uma lista de veículos
def mostrar_tipos(veiculos):
    for v in veiculos:
        print(v.tipo())


# 11. Teste com instâncias de Carro e Moto
carro1 = Carro("Toyota", "Corolla", 2020)
carro2 = Carro("Honda", "Civic", 2021)
moto1 = Moto("Honda", "CB 500", 2022, "esportiva")
moto2 = Moto("Harley-Davidson", "Road King", 2019, "touring")

lista_veiculos = [carro1, moto1, carro2, moto2]
mostrar_tipos(lista_veiculos)
