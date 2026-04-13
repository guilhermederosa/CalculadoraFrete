peso_carga=float(input("Digite o valor do peso do carga em kg: "))
distancia=float(input("Digite a distância em km: "))

# Taxa extra (a), definimos para 0.0005 (cargas leves nao muda muito mas cargas mais pesadas tem um grande impacto no preço final)
# Preço por kg (b), 0.15 reais por kg
# Taxa fixa (c), 100
# Preço por km (k) 0.8 , engloba: gasolina, manutenção do veiculo e pedagio
#Frete minimo 200 (garantir que as despesas sejam cobertas)
preco_frete=(0.0005*(peso_carga**2))+(0.15*peso_carga)+100+(0.8*distancia)
if preco_frete >= 200:
    print(f'O valor total do seu frete ficou R${preco_frete:.2f}')
else:
    print('O valor total do seu frete ficou R$200.00')