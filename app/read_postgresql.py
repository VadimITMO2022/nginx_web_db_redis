import psycopg2
from dotenv import load_dotenv
import os #библиотека операционной системы

def extract_from_postgresql(f_dbname,f_host,f_user,f_password,f_port): 
#    '''
#    load_dotenv()  #загрузить секретные ключи

#    f_dbname = os.getenv("f_dbname")
#    f_host = os.getenv("f_host")
#    f_user = os.getenv("f_user")
#    f_password = os.getenv("f_password")
#    f_port = os.getenv("f_port")
#    '''

  #  print(f_dbname)
  #  print(f_host)
  #  print(f_user)
  #  print(f_password)
  #  print(f_port)


    conn=psycopg2.connect(dbname=f_dbname, host=f_host, user=f_user, password=f_password, port=f_port)

    cursor = conn.cursor()

    # получаем все данные из таблицы people
    cursor.execute("SELECT * FROM goods")

    data = []   # создаем пустой список строк таблицы
    
    for good in cursor.fetchall(): 
        my_list=[]  # создаем пустой список элементов одной строки в таблице
        for g in good:
            my_list.append(g) # добавляем все элементы строки в список my_list
        data.append(my_list) # добавляем все строки в список data

    return data




 
