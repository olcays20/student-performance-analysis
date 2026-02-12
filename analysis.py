import pandas as pd
import matplotlib.pyplot as plt

# CSV dosyasını oku
df = pd.read_csv("student_data.csv")

# İlk 5 satırı göster
print("İlk 5 satir:")
print(df.head())

# Sütun isimlerini göster
print("\nSütunlar:")
print(df.columns)

# Sayısal kolonların ortalamasını al
print("\nOrtalama Değerler:")
print(df.mean(numeric_only=True))

# Bir sayısal sütunu histogramla göster
numeric_columns = df.select_dtypes(include=['int64', 'float64']).columns

if len(numeric_columns) > 0:
    col = numeric_columns[0]
    plt.hist(df[col])
    plt.title(f"{col} Distribution")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()

# En yüksek ortalamaya sahip sütunu bul
averages = df.mean(numeric_only=True)
highest_avg_column = averages.idxmax()

print("\nEn yüksek ortalamaya sahip sütun:", highest_avg_column)
print("Ortalama:", averages.max())

# Belirli bir sütunu analiz eden fonksiyon
def analyze_column(dataframe, column_name):
    if column_name in dataframe.columns:
        print(f"\n--- {column_name} Analizi ---")
        print("Ortalama:", dataframe[column_name].mean())
        print("En yüksek değer:", dataframe[column_name].max())
        print("En düşük değer:", dataframe[column_name].min())
    else:
        print("Böyle bir sütun bulunamadi.")


# İlk sayısal sütunu analiz et
if len(numeric_columns) > 0:
    analyze_column(df, numeric_columns[0])
