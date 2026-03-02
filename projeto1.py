class Carro:
    #1 Método __init__ para inicializar os 3 atributos
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.ligado = False

    #2 Primeiro Método: Exibir informações
    def exibir_detalhes(self):
        status = "Ligado" if self.ligado else "Desligado"
        print(f"Carro: {self.marca} {self.modelo} | Ano: {self.ano} | Status: {status}")

    #3. Segundo Método: Ligar o carro
    def ligar(self):
        if not self.ligado:
            self.ligado = True
            print(f"O {self.modelo} acaba de ligar: Vrum vrum!")
        else:
            print(f"O {self.modelo} já está ligado.")

#Instanciando os Objetos

#Criando o primeiro objeto
carro1 = Carro("Toyota", "Corolla", 2024)

#Criando o segundo objeto
carro2 = Carro("Ford", "Mustang", 1969)

#Criando o terceiro objeto (conforme solicitado na instrução de instanciar três)
carro3 = Carro("Tesla", "Model 3", 2023)

#Executando e demonstrando o funcionamento

print("Informações dos Veículos")
carro1.exibir_detalhes()
carro2.exibir_detalhes()
carro3.exibir_detalhes()

print("\n Testando Métodos")
carro1.ligar()
carro1.exibir_detalhes()