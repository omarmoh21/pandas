import dataframe 
from file_handler import read_csv_file, read_dtype, write_file

def main():
    # TODO: Read data
    dtypes = read_dtype(r"C:\Users\Omar\Documents\GitHub\pandas\titanic_dtype.csv")
    data = read_csv_file(r"C:\Users\Omar\Documents\GitHub\pandas\titanic.csv", dtypes)
    df=dataframe.Dataframe(data, dtypes)
    
    # TODO: Fill missing values
    # Numeric columns → mean
    # Categorical columns → mode
    df.fillna()

    # TODO:Generate statistics file
    df.describe()   
    # TODO:Write cleaned data to CSV
    df.to_csv('data\titanic_cleaned.csv')
    

if __name__ == "__main__":
    main()
