def reconcile_accounts(transactions1, transactions2):
    """
    Função para conciliação de transações financeiras entre duas listas.
    
    Args:
        transactions1: Lista de listas representando transações do primeiro arquivo
        transactions2: Lista de listas representando transações do segundo arquivo
    
    Returns:
        Tupla contendo duas listas modificadas com coluna de status (FOUND/MISSING)
    """
    # Criar cópias das listas para não modificar as originais
    result1 = [transaction[:] for transaction in transactions1]
    result2 = [transaction[:] for transaction in transactions2]
    
    # Converter transações em conjuntos de tuplas para facilitar a busca
    set1 = set(tuple(transaction) for transaction in transactions1)
    set2 = set(tuple(transaction) for transaction in transactions2)
    
    # Adicionar coluna de status para cada transação na primeira lista
    for i, transaction in enumerate(result1):
        transaction_tuple = tuple(transactions1[i])
        if transaction_tuple in set2:
            transaction.append('FOUND')
        else:
            transaction.append('MISSING')
    
    # Adicionar coluna de status para cada transação na segunda lista
    for i, transaction in enumerate(result2):
        transaction_tuple = tuple(transactions2[i])
        if transaction_tuple in set1:
            transaction.append('FOUND')
        else:
            transaction.append('MISSING')
    
    return result1, result2

# Teste
if __name__ == "__main__":
    from pprint import pprint
    
    transactions1 = [
        ['2020-12-04', 'Tecnologia', '16.00', 'Bitbucket'],
        ['2020-12-04', 'Jurídico', '60.00', 'LinkSquares'],
        ['2020-12-05', 'Tecnologia', '50.00', 'AWS']
    ]

    transactions2 = [
        ['2020-12-04', 'Tecnologia', '16.00', 'Bitbucket'],
        ['2020-12-05', 'Tecnologia', '49.99', 'AWS'],
        ['2020-12-04', 'Jurídico', '60.00', 'LinkSquares']
    ]

    out1, out2 = reconcile_accounts(transactions1, transactions2)
    
    print("=== TESTE RECONCILE_ACCOUNTS ===")
    print("Resultado 1:")
    pprint(out1)
    print("\nResultado 2:")
    pprint(out2)
    print("✅ Teste concluído com sucesso!")
