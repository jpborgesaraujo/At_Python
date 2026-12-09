class Animal:
    def __init__(self, nro_patas):
        self.nro_patas = nro_patas

    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}"

class Mamifero(Animal):
    def __init__(self, cor_pelo, **kw):
        self.cor_pelo = cor_pelo
        super().__init__(**kw)
        

class Ave(Animal):
    def __init__(self, cor_bico, **kw):
                self.cor_bico = cor_bico
                super().__init__(**kw)
                


class Gato(Mamifero):
    pass
  

class Ornitorrinco(Mamifero, Ave):
    def __init__(self, cor_bico, cor_pelo, nro_patas):
        print(Ornitorrinco.__mro__)

        super().__init__(cor_pelo=cor_pelo, nro_patas=nro_patas, cor_bico=cor_bico)

gato = Gato(nro_patas=4, cor_pelo="preto")
ornitorrinco = Ornitorrinco(nro_patas=4, cor_pelo="marrom", cor_bico="amarelo")
print(f"Gato: Número de patas: {gato.nro_patas}, Cor do pelo: {gato.cor_pelo}")
print(f"Ornitorrinco: Número de patas: {ornitorrinco.nro_patas}, Cor do pelo: {ornitorrinco.cor_pelo}, Cor do bico: {ornitorrinco.cor_bico}")