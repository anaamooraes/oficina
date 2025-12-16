class OrdemServico: 
  def __init__(self, numero, veiculo, servicos, mao_obra, data_entrada, data_saida, status):
    self.numero = numero 
    self.veiculo = veiculo 
    self.servicos = []
    self.mao_obra = mao_obra
    self.data_entrada = data_entrada
    self.data_saida = data_saida
    self.status = status
    