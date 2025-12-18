def get_col_max(col:list):
    """
    Compute the maximum value of a numerical column.

    Args:
        col (list): A list of numerical values. `None` values are ignored.

    Returns:
        The maximum value in the column (numeric type).
    """
    clen_col=[x for x in col if x is not None]
    if not clen_col:
        return None
    max_value = clen_col[0]
    for value in clen_col:
        if value > max_value:
            max_value = value
    return max_value

def get_col_min(col:list):
    """
    Compute the minimum value of a numerical column.

    Args:
        col (list): A list of numerical values. `None` values are ignored.

    Returns:
        The minimum value in the column (numeric type).
    """
    clen_col=[x for x in col if x is not None]
    if not clen_col:
        return None
    min_value = clen_col[0]
    for value in clen_col:
        if value < min_value:
            min_value = value
    return min_value


    

def get_col_mean(col:list):
    """
    Compute the mean (average) value of a numerical column.

    Args:
        col (list): A list of numerical values. `None` values are ignored.

    Returns:
        The mean value of the column (float).
    """
    total = 0
    count = 0
    for value in col:
        if value is not None:
            total += value
            count += 1
    if count > 0:
        return total / count
    else:
        return None 
        
def get_col_median(col:list):
    """
    Compute the median value of a numerical column.

    Args:
        col (list): A list of numerical values. `None` values are ignored.

    Returns:
        The median value of the column (numeric type).
    """
    clen_col=[x for x in col if x is not None]
    if not clen_col:
        return None 
    sorted_col = sorted(clen_col)
    length = len(sorted_col)
    if length % 2 == 1:
        return sorted_col[length // 2]
    else:
        return (sorted_col[length // 2 - 1] + sorted_col[length // 2]) / 2
    
def get_col_mode(col:list):
    """
    Compute the mode (most frequent value) of a column.

    Args:
        col (list): A list of values. `None` values are ignored.

    Returns:
        The mode value of the column. If multiple values have the same
        frequency, the first encountered is returned.
    """
    clen_col=[x for x in col if x is not None]
    if not clen_col:
        return None 
    freq = {}   
    for value in clen_col:
        if value in freq:
            freq[value] += 1
        else:
            freq[value] = 1         
    max_count = 0
    mode = None
    for value in clen_col:
        if freq[value] > max_count:
            max_count = freq[value]
            mode = value
    return mode 
                
def get_stat(data:dict, dtypes:dict, function):
    """
    Apply a statistical function to all numerical columns in a dataset.

    Args:
        data (dict): Dictionary where keys are column names and values are lists of column values.
        dtypes (dict): Dictionary where keys are column names and values are data types ('int', 'float', 'string').
        function (function): A function to apply to each numerical column (e.g., get_col_max, get_col_mean).

    Returns:
        dict: A dictionary where keys are column names and values are the result
        of applying the function to that column. Only numerical columns are processed.
    """
    result = {}
    for col_name, col_values in data.items():
        if dtypes[col_name] in ['int', 'float']:
            result[col_name] = function(col_values)
    return result





