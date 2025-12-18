from file_handler import read_csv_file, read_dtype, write_file
from stats import get_col_max, get_col_min, get_col_mean, get_col_median, get_col_mode


class Dataframe:
    def __init__(self, data:dict, dtype:dict):
        self.data = data
        self.dtype = dtype
        self.null_counts = {}
        self.stats = {}
        
    
    #TODO: define read_csv(data_path, dtype_path)
    def read_csv(self, data_path, dtype_path):
        self.data = read_csv_file(data_path, dtype_path)
        self.dtype = read_dtype(dtype_path)
        
    #TODO: define count_nulls()
    def count_nulls(self):
        self.null_counts = {}
        for col_name, col_values in self.data.items():
            count = 0
            for value in col_values:
                if value is None:
                    count += 1
            self.null_counts[col_name] = count
        return self.null_counts
    
    #TODO: define describe()
    def describe(self):
        self.stats = {}
        for col_name, col_values in self.data.items():
            if self.dtype[col_name] in ['int', 'float']:
                self.stats[col_name] = {'max': get_col_max(col_values),
                'min': get_col_min(col_values),'mean': get_col_mean(col_values),
                'median': get_col_median(col_values),'mode': get_col_mode(col_values)}
        return self.stats
    
        
    #TODO: define fillna() 
    def fillna(self):
        self.data = {}
        for col_name, col_values in self.data.items():
            if self.dtype[col_name] in ['int', 'float']:
                self.data[col_name] = [get_col_mean(col_values) if value is None else value for value in col_values]
            elif self.dtype[col_name] == 'string':
                self.data[col_name] = [get_col_mode(col_values) if value is None else value for value in col_values]
        return self.data
   
        
    #TODO: define to_csv()
    def to_csv(self, file_path):
        write_file(file_path, self.data)
    
            
                       
    
    
    
    
