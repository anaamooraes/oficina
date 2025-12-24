from app.models.cliente import Cliente
from app.models.veiculo import Veiculo

class OrdemServico: 
  def __init__(self, numero, veiculo):
    self.numero = numero 
    self.veiculo = veiculo 
    self.servicos = []
    self.valor_total = 0
    
  def adicionar_servico(self, descricao, valor):
    self.servicos.append((descricao, valor))
  
  def calcular_total(self):
    self.valor_total = sum(valor for _, valor in self.servicos)
  
  def exibir_ordem(self):
    print(f'OS nº {self.numero}')
    print(f'Cliente: {self.veiculo.cliente.nome}')
    print(f'Veículo: {self.veiculo.modelo} ({self.veiculo.placa})')
    print('Serviços: ')
    for desc, valor in self.servicos:
      print(f'{desc}: R${valor}')
    print(f'Total: R${self.valor_total}')
    
cliente = Cliente("Ana", "568958959", "99999-9999", "rua osvaldo ferreira")
veiculo = Veiculo("ABC-1234", "Gol", 2015, "Prata", cliente)

os = OrdemServico(1, veiculo)
os.adicionar_servico("Troca de óleo", 120)
os.adicionar_servico("Alinhamento", 80)

os.calcular_total()
os.exibir_ordem()