from app.models.cliente import Cliente

class Veiculo:
  def __init__(self, placa, modelo, ano, cor, cliente):
    self.placa = placa 
    self.modelo = modelo 
    self.ano = ano 
    self.cor = cor
    self.cliente = cliente
    
  