peso_carga=float(input("Digite o valor do peso da carga em kg: "))
distancia=float(input("Digite a distância em km: "))

# Taxa extra (a), definimos para 0.0005 (cargas leves sofrem pouca influência, enquanto cargas pesadas aumentam significativamente o custo)
a=0.0005
# Preço por kg (b), 0.15 reais por kg
b=0.15
# Taxa fixa (c), 100
c=100
# Preço por km (k) 0.8 , engloba: custos do veículo e pedágio
k=0.8
#Frete minimo 200 (garantir que as despesas sejam cobertas)
frete_min=200
preco_frete=(a*(peso_carga**2))+(b*peso_carga)+c+(k*distancia)
if preco_frete >= frete_min:
    print(f'O valor total do seu frete ficou R${preco_frete:.2f}')
else:
    print(f'O valor total do seu frete ficou R${frete_min:.2f}')