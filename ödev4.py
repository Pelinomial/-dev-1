#1)Numpy bölümü
import numpy as np

np.random.seed(42)
random_matrix=np.random.randint(0,100,25).reshape(5,5)
print("------Matris-----")
print(random_matrix)
print(f"---Ortalama:{random_matrix.mean()}")
print(f"---Standart s.: {random_matrix.std()}")
print(f"---Varyans:{random_matrix.var()}")
print(f"---En büyük değer:{random_matrix.max()}")
print(f"---En küçük değer:{random_matrix.min()}")
print(f"---Köşegen toplamı:{random_matrix.diagonal().sum()}")

#%%
np.random.seed(42)
student_points=np.random.normal(50,15,1000)
print(f"---Ortalama:{student_points.mean()}---")
print(f"---Standart s.: {student_points.std()}")
print(f"---Medyan:{np.median(student_points)}")
print(f"---502den düşük:{np.sum(student_points<50)}")

#%%
#pandas bölümü
import pandas as pd
df=pd.read_csv("C:\Users\admin\Desktop\data.csv",sep=';')
df

#%%
print("-----Ortalama puanlar-----")
print(df[["Matematik","Fizik","Kimya"]].mean())

#%%
print("---En yüksek matematik notunasahip öğrenci---")
print(df.loc["Matematik".idmax()])

#%%
df["Ortalama"]=df[["Matematik","Fizik","Kimya"]].mean(axis=1)
print("---Ortalamalı tablo---")
print(df)

#%%
Bolumler=df.groupby("Bölüm")[["Matematik","Fizik","Kimya","Ortalama"]].mean()
print(Bolumler)
#%%
print("---Ortalaması 70 üzeri---")
