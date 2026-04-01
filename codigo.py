# ====================================================================
# SISTEMA FARMÁCIA 2026 - FASE 2 (POO)
# Paradigma: Orientação a Objetos
# Arquitetura: Encapsulada e Segura
# ====================================================================

# Alunos
# Cauan Guimarães Gomes
# Gabriel Denardi
# Henrique Feijó
# Matheus Henrique
# Matheus Lima
# Murilo Silva
# Nicolas Martino
# Pedro Otávio

# =========================
# CLASSE BASE
# =========================
class Medicamento:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.__preco = preco         
        self.__estoque = estoque

    # Método de venda
    def vender(self, quantidade):
        print(f"\n--- Venda de {quantidade}x {self.nome} ---")
        
        if quantidade <= 0:
            print("Erro: Quantidade inválida.")
            return
        
        if self.__estoque >= quantidade:
            self.__estoque -= quantidade
            valor_total = quantidade * self.__preco
            print(f"Venda realizada com sucesso!")
            print(f"Total: R$ {valor_total:.2f}")
            print(f"Estoque restante: {self.__estoque}")
        else:
            print("Erro: Estoque insuficiente.")

    # Gets
    def get_estoque(self):
        return self.__estoque

    def get_preco(self):
        return self.__preco

    def exibir_info(self):
        print(f"{self.nome} | Preço: R$ {self.__preco:.2f} | Estoque: {self.__estoque}")


# =========================
# CLASSE FILHA - COMUM
# =========================
class MedicamentoComum(Medicamento):
    def vender(self, quantidade):
        print(f"\n[Medicamento Comum]")
        super().vender(quantidade)


# =========================
# CLASSE FILHA - GENÉRICO
# =========================
class MedicamentoGenerico(Medicamento):
    def vender(self, quantidade):
        print(f"\n[Medicamento Genérico - Desconto aplicado]")

        if quantidade <= 0:
            print("Erro: Quantidade inválida.")
            return

        # Acesso indireto via método (boa prática)
        preco = self.get_preco()
        estoque = self.get_estoque()

        if estoque >= quantidade:
            desconto = 0.20  # 20% de desconto
            preco_com_desconto = preco * (1 - desconto)

            # Aqui usamos a lógica de redução chamando o "super"
            # mas precisamos atualizar manualmente o estoque com segurança
            self._Medicamento__estoque -= quantidade  # acesso controlado interno

            total = quantidade * preco_com_desconto

            print(f"Desconto de 20% aplicado!")
            print(f"Total: R$ {total:.2f}")
            print(f"Estoque restante: {self.get_estoque()}")
        else:
            print("Erro: Estoque insuficiente.")


# =========================
# NOVO TIPO (POLIMORFISMO)
# =========================
class Cosmetico(Medicamento):
    def vender(self, quantidade):
        print(f"\n[Cosmético - Venda livre]")

        # Reutiliza comportamento padrão
        super().vender(quantidade)


# =========================
# SISTEMA (GERENCIAMENTO)
# =========================
class Farmacia:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, produto):
        self.produtos.append(produto)

    def listar_produtos(self):
        print("\n[ Lista de Produtos ]")
        for p in self.produtos:
            p.exibir_info()

    def vender_produto(self, nome, quantidade):
        for p in self.produtos:
            if p.nome == nome:
                p.vender(quantidade)
                return
        print("Produto não encontrado.")


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    farmacia = Farmacia()

    # Criando produtos
    med1 = MedicamentoComum("Paracetamol", 10.0, 50)
    med2 = MedicamentoGenerico("Dipirona Genérica", 8.0, 30)
    cos1 = Cosmetico("Protetor Solar", 25.0, 20)

    # Adicionando ao sistema
    farmacia.adicionar_produto(med1)
    farmacia.adicionar_produto(med2)
    farmacia.adicionar_produto(cos1)

    # Exibindo estoque inicial
    farmacia.listar_produtos()

    # Vendas (polimorfismo acontecendo aqui)
    farmacia.vender_produto("Paracetamol", 10)
    farmacia.vender_produto("Dipirona Genérica", 5)
    farmacia.vender_produto("Protetor Solar", 2)

    # Tentativa de erro
    farmacia.vender_produto("Paracetamol", 100)

    # Estado final
    farmacia.listar_produtos()

    # =========================
    # TENTATIVA DE "HACKEAR"
    # =========================
    print("\n--- Tentativa de acessar estoque diretamente ---")
    
    try:
        med1.__estoque = -999  # NÃO altera o verdadeiro atributo!
        print("Tentativa feita...")
    except:
        print("Erro ao acessar atributo privado")

    # Mostrando que o estoque continua protegido
    farmacia.listar_produtos()