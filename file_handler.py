def read_csv_file(file_path, dtypes:dict):
    """
    Read a CSV file and convert each column to the specified data type.

    Args:
        file_path (str): Path to the CSV data file.
        dtypes (dict): Dictionary mapping column names to data types ('int', 'float', 'string').

    Returns:
        dict: A dictionary where keys are column names and values are lists of column values.
              Missing values (empty strings) are replaced with None.
    
    """
    with open(file_path, 'r') as file:
        lines = file.readlines()
        headers = lines[0].strip().split(',')
        data = {col: [] for col in headers}
        for line in lines[1:]:
            row = line.strip().split(',')
            for i, value in enumerate(row):
                col_name = headers[i]
                if value == '':
                    data[col_name].append(None)
                else:
                    if dtypes[col_name] == 'int':
                        data[col_name].append(int(value))
                    elif dtypes[col_name] == 'float':
                        data[col_name].append(float(value))
                    else:
                        data[col_name].append(value)

        return data

        

    pass

def read_dtype(file_path):
    """
    Read a CSV file containing column names and their data types.

    Args:
        file_path (str): Path to the CSV file containing column names and types.

    Returns:
        dict: A dictionary where keys are column names and values are data types ('int', 'float', 'string').
    """
    with open(file_path, 'r') as file:
        lines = file.readlines()
        dtypes = {}

        for line in lines[1:]:
            row = line.strip().split(',')
            column_name = row[0].strip()
            data_type = row[1].strip()
            dtypes[column_name] = data_type

        return dtypes
        
    pass
            
def write_file(file_path, data:dict):
    """
    Write a data dictionary to a CSV file.

    Args:
        file_path (str): Path to the output CSV file.
        data (dict): Dictionary where keys are column names and values are lists of column values.

    Returns:
        None
    """
    with open(file_path, 'w') as file:
        headers = ','.join(data.keys()) + '\n'
        file.write(headers)
        num_rows = len(next(iter(data.values())))
        for i in range(num_rows):
            row = []
            for value in data.values():
                if value[i] is None:
                    row.append('')
                else:
                    row.append(str(value[i]))
            file.write(','.join(row) + '\n')
            
    pass