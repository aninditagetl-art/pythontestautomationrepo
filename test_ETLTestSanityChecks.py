import pytest
import pandas as pd

#test if there are any duplicate records in target system
def test_checkDuplicates():
    target_df =pd.read_csv("target1.csv", sep=",")
    count = target_df.duplicated().sum()
    assert count == 0 , "Duplication found-please verify the target"

#test if target is not blank
def test_DataCompleteness():
    target_df = pd.read_csv('target1.csv')
    assert not target_df.empty,"Target file is empty-please verify the ETL process"

#test if depno is a mandatory column
def test_deptNoForNullValueCheck():
    target_df = pd.read_csv('target1.csv')
    isDeptNoNULL = target_df['depno'].isnull().any()
    assert isDeptNoNULL == False,"depno is having a null value-please check"

   
#test if eno is always a primary key
def test_enoForUniqueValueCheck():
    target_df = pd.read_csv('target1.csv')
    totalcount = target_df['eno'].count()
    deptNoUniqueValueCount = len(target_df['eno'].unique())
    assert totalcount == deptNoUniqueValueCount,"eno column values are not unique-please check"
