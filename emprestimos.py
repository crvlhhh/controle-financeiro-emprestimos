# CONTROLE DE EMPRÉSTIMOS EM FAMÍLIA
#
# Regras de código do enunciado:
# 1. Roda no terminal, em Python 3, só com o que foi visto, sem bibliotecas externas.
# 2. Menu em laço, que repete até o usuário escolher sair.
# 3. Pelo menos três funcionalidades.
# 4. Decisões com regras do problema real.
# 5. Pelo menos uma lista e um dicionário.
# 6. Validar entradas (opção inexistente, negativo, vazio) e pedir de novo.
# 7. Nomes claros e comentários nos trechos menos óbvios.
# 8. Apenas dados fictícios.

# Limites do programa. O de juros é um exemplo: confirme o limite legal atual.
JUROS_MAXIMO = 1.0        # % ao mês
VALOR_MAXIMO = 100000.0
MESES_MAXIMO = 60

emprestimos = []          # lista em que cada empréstimo é um dicionário

while True:
    print("\n=== EMPRÉSTIMOS ===")
    print("1 - Cadastrar empréstimo")
    print("2 - Listar empréstimos")
    print("3 - Registrar pagamento")
    print("4 - Resumo")
    print("0 - Sair")
    opcao = input("Opção: ").strip()

    if opcao == "1":
        nome = input("Nome (fictício): ").strip()
        while nome == "":
            nome = input("O nome não pode ficar vazio: ").strip()

        # aceita centavos com vírgula ou ponto
        valor = 0.0
        while valor <= 0 or valor > VALOR_MAXIMO:
            texto = input("Valor emprestado (R$): ").strip().replace(",", ".")
            if texto.replace(".", "", 1).isdigit():
                valor = round(float(texto), 2)
            else:
                valor = 0.0
            if valor <= 0 or valor > VALOR_MAXIMO:
                print("Valor inválido. Use de 0,01 até", VALOR_MAXIMO)

        # juros zero é permitido
        juros = -1.0
        while juros < 0 or juros > JUROS_MAXIMO:
            texto = input("Juros ao mês (%): ").strip().replace(",", ".")
            if texto.replace(".", "", 1).isdigit():
                juros = float(texto)
            else:
                juros = -1.0
            if juros < 0 or juros > JUROS_MAXIMO:
                print("Juros inválidos. Use de 0 até", JUROS_MAXIMO)

        meses = 0
        while meses < 1 or meses > MESES_MAXIMO:
            texto = input("Prazo em meses: ").strip()
            if texto.isdigit():
                meses = int(texto)
            else:
                meses = 0
            if meses < 1 or meses > MESES_MAXIMO:
                print("Prazo inválido. Use de 1 até", MESES_MAXIMO)

        # juros simples: incidem só sobre o valor emprestado
        total = round(valor + valor * juros / 100 * meses, 2)
        emprestimos.append({"nome": nome, "valor": valor, "total": total, "pago": 0.0})
        print(f"Cadastrado. Total a receber: R$ {total:.2f}")

    elif opcao == "2" or opcao == "3":
        if len(emprestimos) == 0:
            print("Nenhum empréstimo cadastrado.")
        else:
            for indice in range(len(emprestimos)):
                item = emprestimos[indice]
                saldo = round(item["total"] - item["pago"], 2)
                if saldo == 0:
                    situacao = "QUITADO"
                else:
                    situacao = "em aberto"
                print(f"{indice + 1}. {item['nome']} | total R$ {item['total']:.2f} "
                      f"| falta R$ {saldo:.2f} | {situacao}")

            # a opção 3 usa a mesma lista para escolher quem pagou
            if opcao == "3":
                texto = input("Número do empréstimo: ").strip()
                while not texto.isdigit() or int(texto) < 1 or int(texto) > len(emprestimos):
                    texto = input("Número inválido. Digite de novo: ").strip()
                item = emprestimos[int(texto) - 1]
                saldo = round(item["total"] - item["pago"], 2)

                if saldo == 0:
                    print("Esse empréstimo já está quitado.")
                else:
                    pagamento = 0.0
                    while pagamento <= 0 or pagamento > saldo:
                        texto = input("Valor pago (R$): ").strip().replace(",", ".")
                        if texto.replace(".", "", 1).isdigit():
                            pagamento = round(float(texto), 2)
                        else:
                            pagamento = 0.0
                        if pagamento <= 0 or pagamento > saldo:
                            print(f"Inválido. Use de 0,01 até {saldo:.2f}")
                    item["pago"] = round(item["pago"] + pagamento, 2)
                    print(f"Pagamento registrado. Falta R$ {item['total'] - item['pago']:.2f}")

    elif opcao == "4":
        total_emprestado = 0.0
        total_recebido = 0.0
        total_a_receber = 0.0
        for item in emprestimos:
            total_emprestado += item["valor"]
            total_recebido += item["pago"]
            total_a_receber += item["total"] - item["pago"]
        print(f"Emprestado: R$ {total_emprestado:.2f}")
        print(f"Recebido:   R$ {total_recebido:.2f}")
        print(f"A receber:  R$ {total_a_receber:.2f}")

    elif opcao == "0":
        print("Até logo!")
        break

    else:
        print("Opção inválida.")
