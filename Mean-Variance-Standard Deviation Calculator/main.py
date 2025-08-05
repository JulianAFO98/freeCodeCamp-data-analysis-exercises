import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    array = np.array(list)
    matrix = array.reshape(3,3)

    mean_ax1 = matrix.mean(axis=0).tolist()
    mean_ax2 = matrix.mean(axis=1).tolist()
    mean_flattened = float(array.mean())

    var_ax1 = matrix.var(axis=0).tolist()
    var_ax2 = matrix.var(axis=1).tolist()
    var_flattened = float(array.var())

    std_ax1 = matrix.std(axis=0).tolist()
    std_ax2 = matrix.std(axis=1).tolist()
    std_flattened = float(array.std())

    max_ax1 = matrix.max(axis=0).tolist()
    max_ax2 = matrix.max(axis=1).tolist()
    max_flattened = int(array.max())

    min_ax1 = matrix.min(axis=0).tolist()
    min_ax2 = matrix.min(axis=1).tolist()
    min_flattened = int(array.min())

    sum_ax1 = matrix.sum(axis=0).tolist()
    sum_ax2 = matrix.sum(axis=1).tolist()
    sum_flattened = int(array.sum())

    calculations = {
        'mean': [mean_ax1, mean_ax2,mean_flattened],
        'variance': [var_ax1,var_ax2,var_flattened],
        'standard deviation': [std_ax1,std_ax2,std_flattened],
        'max': [max_ax1,max_ax2,max_flattened],
        'min': [min_ax1,min_ax2,min_flattened],
        'sum': [sum_ax1,sum_ax2,sum_flattened]
    }


    return calculations



print(calculate([0,1,2,3,4,5,6,7,8]))