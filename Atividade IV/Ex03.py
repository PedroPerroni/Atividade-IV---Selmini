from collections import deque


class Rede:
    def __init__(self):
        self.vizinhos = {}

    def inserir_roteador(self, endereco, conexoes):
        if endereco not in self.vizinhos:
            self.vizinhos[endereco] = []
        for c in conexoes:
            if c not in self.vizinhos:
                self.vizinhos[c] = []
            if c not in self.vizinhos[endereco]:
                self.vizinhos[endereco].append(c)
            if endereco not in self.vizinhos[c]:
                self.vizinhos[c].append(endereco)

    def tabela_de_roteamento(self, endereco):
        tabela = {}
        visitado = {}
        fila = deque()

        visitado[endereco] = True
        for viz in sorted(self.vizinhos.get(endereco, [])):
            if viz not in visitado:
                visitado[viz] = True
                tabela[viz] = viz
                fila.append(viz)

        while fila:
            atual = fila.popleft()
            for viz in sorted(self.vizinhos.get(atual, [])):
                if viz not in visitado:
                    visitado[viz] = True
                    tabela[viz] = tabela[atual]
                    fila.append(viz)

        return tabela


def main():
    rede = Rede()

    while True:
        print("===== MENU =====")
        print("1. Inserir novo roteador na rede")
        print("2. Imprimir a tabela de roteamento")
        print("3. Finalizar a aplicacao")
        opcao = input("Opcao: ")

        if opcao == "1":
            endereco = input("Endereco do novo roteador: ")
            conexoes_str = input("Conexoes: ")
            if conexoes_str.strip() == "":
                conexoes = []
            else:
                conexoes = conexoes_str.strip().split()
            rede.inserir_roteador(endereco, conexoes)
            print("Roteador {} inserido.".format(endereco))

        elif opcao == "2":
            endereco = input("Endereco do roteador: ")
            tabela = rede.tabela_de_roteamento(endereco)
            print("Tabela de {}:".format(endereco))
            for destino in sorted(tabela.keys()):
                print("{} -> {}".format(destino, tabela[destino]))

        elif opcao == "3":
            print("Aplicacao finalizada.")
            break

        print()


if __name__ == "__main__":
    main()
