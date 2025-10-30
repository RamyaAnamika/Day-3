import pandas as pd

class DataAnalyzer:
    def __init__(self, df):
        self.df = df

    def show_summary(self):
        print("Data Summary:")
        print(self.df.info())
        print(self.df.describe())

    def get_column_stats(self, column_name):
        print(f"Statistics for {column_name}:")
        print(self.df[column_name].describe())

    def impute_missing_values(self, column_name, strategy='mean'):
        if strategy == 'mean':
            value = self.df[column_name].mean()
        elif strategy == 'median':
            value = self.df[column_name].median()
        else:
            print("Use 'mean' or 'median' only.")
            return
        
        # ✅ Fixed: Avoid inplace=True (no warning)
        self.df[column_name] = self.df[column_name].fillna(value)
        print(f"Missing values in {column_name} filled with {strategy} ({value})")

# Example data
data = {
    'Age': [25, 30, None, 22, 28],
    'Salary': [50000, 54000, 58000, None, 62000]
}

df = pd.DataFrame(data)


analyzer = DataAnalyzer(df)


analyzer.show_summary()
analyzer.get_column_stats('Age')
analyzer.impute_missing_values('Salary', 'mean')

print("\nUpdated DataFrame:")
print(analyzer.df)
