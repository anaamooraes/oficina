from app.models.cliente import Cliente
from app.models.veiculo import Veiculo
from app.models.ordem_servico import OrdemServico

cliente = Cliente("Ana", "99999-9999", "168486416", "rua osvaldo")
veiculo = Veiculo("ABC-1234", "Gol", 2015, "Prata", cliente)

os = OrdemServico(1, veiculo)
os.adicionar_servico("Troca de óleo", 120)
os.adicionar_servico("Alinhamento", 80)
os.calcular_total()
os.exibir_ordem()