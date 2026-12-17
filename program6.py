import pandas as pd
def create_frame():
    n=int(input("enter number of students"))
    marks=[]
    names=[]
    for i in range(n):
        name=input("enter name of student")
        mark=int(input("enter marks os tudent"))
        names.append(name)
        marks.append(mark)
    Data={
        "Marks":marks,
        "Names":names
    }
    df=pd.DataFrame(Data)
    return df
def add_row(df):
    def get_grade(Marks):
        if Marks>=80:
            return 'A'
        elif Marks>=50:
            return 'B'
        else:
            return 'C'
    df['Grade']=df['Marks'].apply(get_grade)
    return df
def filtered(df):
    return df[df['Marks']>50]
def sorted(df):
    return df.sort_values(by="Marks", ascending=False)

df=create_frame()
print("dataframe created")
print(df)

df=add_row(df)
print("added row")
print(df)

df=filtered(df)
print("filtered")
print(df)

df=sorted(df)
print("sorted")
print(df)