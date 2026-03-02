class ItemBiblioteca:
    def __init__(self, codigo, titulo, ano, disponivel):
        self.__codigo = codigo
        self.__titulo = titulo
        self.__ano = ano
        self.__disponivel = disponivel

    def exibir_detalhes(self):
        pass

    def set_emprestar(self):
        if self.__disponivel:
            self.__disponivel == False
            print("Item emprestado com sucesso")
        else:
            print("Item já está emprestado.")
