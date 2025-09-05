def converter_cm_para_metros(cm):
    metros = cm / 100
    return metros

centimetros = float(input("Digite o valor em centímetros: "))
metros = converter_cm_para_metros(centimetros)
print(f"{centimetros} cm é igual a {metros} metros.")
