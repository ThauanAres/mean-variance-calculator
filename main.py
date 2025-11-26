import numpy as np

def calculate(numbers):
    # Verifica se a lista tem exatamente 9 números
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    # Converte a lista para uma matriz 3x3
    matrix = np.array(numbers).reshape(3, 3)

    # Cálculos
    mean_axis1 = np.mean(matrix, axis=0).tolist()
    mean_axis2 = np.mean(matrix, axis=1).tolist()
    mean_flat = np.mean(matrix).item()

    var_axis1 = np.var(matrix, axis=0).tolist()
    var_axis2 = np.var(matrix, axis=1).tolist()
    var_flat = np.var(matrix).item()

    std_axis1 = np.std(matrix, axis=0).tolist()
    std_axis2 = np.std(matrix, axis=1).tolist()
    std_flat = np.std(matrix).item()

    max_axis1 = np.max(matrix, axis=0).tolist()
    max_axis2 = np.max(matrix, axis=1).tolist()
    max_flat = np.max(matrix).item()

    min_axis1 = np.min(matrix, axis=0).tolist()
    min_axis2 = np.min(matrix, axis=1).tolist()
    min_flat = np.min(matrix).item()

    sum_axis1 = np.sum(matrix, axis=0).tolist()
    sum_axis2 = np.sum(matrix, axis=1).tolist()
    sum_flat = np.sum(matrix).item()

    # Retorna tudo como o freeCodeCamp exige
    return {
        'mean': [mean_axis1, mean_axis2, mean_flat],
        'variance': [var_axis1, var_axis2, var_flat],
        'standard deviation': [std_axis1, std_axis2, std_flat],
        'max': [max_axis1, max_axis2, max_flat],
        'min': [min_axis1, min_axis2, min_flat],
        'sum': [sum_axis1, sum_axis2, sum_flat]
    }


