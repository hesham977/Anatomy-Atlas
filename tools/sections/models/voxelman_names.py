import openpyxl,re
N={}
for r in openpyxl.load_workbook('/mnt/user-data/uploads/aec036f7-SIO_Object_Labels.xlsx').active.iter_rows(values_only=True):
    for c in r[1:]:
        if c is not None: N[int(c)]=r[0].strip()
