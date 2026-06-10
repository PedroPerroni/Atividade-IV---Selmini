
class No:
    def __init__(self, peso, caractere=None, esquerda=None, direita=None):
        self.peso = peso
        self.caractere = caractere
        self.esquerda = esquerda
        self.direita = direita


class FilaDePrioridade:
    def __init__(self):
        self._heap = []
        self._contador = 0

    def inserir(self, no):
        entrada = (no.peso, self._contador, no)
        self._contador += 1
        self._heap.append(entrada)
        self._subir(len(self._heap) - 1)

    def remover_minimo(self):
        if len(self._heap) == 1:
            return self._heap.pop()[2]
        raiz = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._descer(0)
        return raiz[2]

    def tamanho(self):
        return len(self._heap)

    def _subir(self, i):
        while i > 0:
            pai = (i - 1) // 2
            if self._heap[i] < self._heap[pai]:
                self._heap[i], self._heap[pai] = self._heap[pai], self._heap[i]
                i = pai
            else:
                break

    def _descer(self, i):
        n = len(self._heap)
        while True:
            menor = i
            esq = 2 * i + 1
            dir_ = 2 * i + 2
            if esq < n and self._heap[esq] < self._heap[menor]:
                menor = esq
            if dir_ < n and self._heap[dir_] < self._heap[menor]:
                menor = dir_
            if menor != i:
                self._heap[i], self._heap[menor] = self._heap[menor], self._heap[i]
                i = menor
            else:
                break


def frequencias(texto):
    freq = {}
    for ch in texto:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


def _construir_arvore(texto):
    freq = frequencias(texto)

    ordem_primeira_ocorrencia = []
    for ch in texto:
        if ch not in ordem_primeira_ocorrencia:
            ordem_primeira_ocorrencia.append(ch)

    fila = FilaDePrioridade()
    for ch in ordem_primeira_ocorrencia:
        fila.inserir(No(peso=freq[ch], caractere=ch))

    while fila.tamanho() > 1:
        esq = fila.remover_minimo()
        dir_ = fila.remover_minimo()
        pai = No(peso=esq.peso + dir_.peso, esquerda=esq, direita=dir_)
        fila.inserir(pai)

    return fila.remover_minimo()


def _extrair_codigos(no, prefixo, tabela):
    if no.caractere is not None:
        tabela[no.caractere] = prefixo if prefixo else "0"
        return
    if no.esquerda:
        _extrair_codigos(no.esquerda, prefixo + "0", tabela)
    if no.direita:
        _extrair_codigos(no.direita, prefixo + "1", tabela)


def gerar_codigos(texto):
    raiz = _construir_arvore(texto)
    tabela = {}
    _extrair_codigos(raiz, "", tabela)
    return tabela


def bits_comprimidos(texto):
    freq = frequencias(texto)
    codigos = gerar_codigos(texto)
    return sum(freq[ch] * len(codigos[ch]) for ch in freq)


def estatisticas(texto):
    bits_orig = len(texto) * 8
    bits_comp = bits_comprimidos(texto)
    taxa = (bits_orig - bits_comp) / bits_orig * 100
    return bits_orig, bits_comp, taxa


def main():
    texto = input("Digite o texto: ")

    if not texto:
        print("Texto vazio. Nada a codificar.")
        return

    codigos = gerar_codigos(texto)
    freq = frequencias(texto)

    ordem = []
    for ch in texto:
        if ch not in ordem:
            ordem.append(ch)

    print()
    print("Tabela de codigos:")
    for ch in ordem:
        cod = codigos[ch]
        comp = len(cod)
        fc = freq[ch] * comp
        exibir = "ESP" if ch == ' ' else ch
        print("  {} -> codigo: {}  frequencia: {}  comprimento: {}  freq x compr: {}".format(
            exibir, cod, freq[ch], comp, fc))

    bits_orig, bits_comp, taxa = estatisticas(texto)
    print()
    print("Bits originais: {}".format(bits_orig))
    print("Bits comprimidos: {}".format(bits_comp))
    print("Taxa de compressao: {:.1f}%".format(taxa))


if __name__ == "__main__":
    main()
