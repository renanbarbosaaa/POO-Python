class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome
        self.categoria = categoria
        self.ativo = False
        Restaurante.restaurantes.append(self)


    def __str__(self):
        return f'{self.nome} | {self.categoria}' 
    
    def listar_restaurantes():
        for restaurente in Restaurante.restaurantes:
            print(f'{restaurente.nome} | {restaurente.categoria} | {restaurente.ativo}')
        
restaurante_praca = Restaurante('Praça', 'Gourmet')
restaurante_pizza = Restaurante('Pizza Express', 'Italiana')

Restaurante.listar_restaurantes()