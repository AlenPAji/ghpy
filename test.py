import pandas as pd

import numpy as np

data=pd.read_csv("students_messy.csv")
print(len(data))
# print(data.loc[1,["Age", "Phone"]])
data.drop_duplicates(inplace=True)
print(len(data))
data.map(lambda x:x.strip() if isinstance(x,str) else x)
data.replace(r'^\s*$',np.nan,regex=True,inplace=True)
print(data)
data['Name']=data["Name"].str.title().str.replace(r'[^a-zA-Z ]','',regex=True)
data.dropna(subset=["Name","Age","Phone"],inplace=True)
print(len(data))
print(data)
data['Name']=data["Name"].str.title().str.replace(r'[^a-zA-Z ]','',regex=True)
data.replace(r'^\s*$',np.nan,regex=True,inplace=True)
data.dropna(subset=["Name","Age","Phone"],inplace=True)
print(data)
data["Age"]=pd.to_numeric(data["Age"],errors='coerce')
data.loc[(data["Age"]<3) | (data["Age"]>25),"Age"]=np.nan

data.dropna(subset=["Name","Age","Phone"],inplace=True)
print(len(data))
data['Gender']=data['Gender'].str.lower().map({
    "male": "Male", "m": "Male", "boy": "Male",
    "female": "Female", "f": "Female", "girl": "Female"
})
# data["Gender"].fillna("Other", inplace=True)
data["Gender"]=data["Gender"].fillna("Other")
print(data)
# data["Phone"]=data["Phone"].str.replace(r'[^\d{10}$]',np.nan,regex=True)
# data["Phone"] = data["Phone"].str.replace(r'[^\d{10}$]', np.nan, regex=True)
data["Phone"]=data["Phone"].astype(str)
data["Phone"]=data["Phone"].replace(r'[^\d{10}$]', np.nan, regex=True)

print(data[["Name", "Phone"]])
grade=["A","B","C","D","E","F"]
data.dropna(subset=["Phone"],inplace=True)
print(data)

data["Grade"]=data["Grade"].astype(str).replace(r'[^A-F]',np.nan,regex=True)
print(data)
