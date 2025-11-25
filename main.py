from http.client import HTTPException
from fastapi import FastAPI
import psycopg2
import pandas as pd
# create FastAPI object
app = FastAPI()


def getConnection():
    # create connection
    conn = psycopg2.connect(
        dbname="neondb", 
        user="neondb_owner", 
        password="npg_sLfVg8iW4EwO",
        host="ep-steep-water-a102fmjl-pooler.ap-southeast-1.aws.neon.tech",
    )

    return conn

#endpoint untuk menampilkan halaman utama/beranda 
@app.get('/')
def getWelcome():
    return {
        "msg": "sample-fastapi-pg"
    }

# endpoint untuk menampilkan data dari csv
@app.get('/data')
def getData():
    #code untuk membaca data dari csv
    df = pd.read_csv('data.csv')

    return df.to_dict(orient='records')

#enpoint untuk menampilkan data filter
@app.get('/data/{lokasi}')#url parameter atau path parameter
def getData(lokasi: str):
    #code untuk membaca data dari csv
    df = pd.read_csv('data.csv')
    
    #filter 
    result = df[df.lokasi == lokasi]
    #cek filter
    #jika kosong/gaada -. respon error 404
    if len(result) == 0:
        raise HTTPException(status_code = 404, detail="Data not found")
    
    return result.to_dict(orient='records')

@app.get("/profiles")
async def getProfiles():
    #get connection
    conn = getConnection()
    #membaca data dari db(database)
    df = pd.read_sql("select * from profiles;",conn)

# @app.get(...)
# async def getProfileById():
#     pass


# @app.post(...)
# async def createProfile():
#     pass


# @app.patch(...)
# async def updateProfile():
#     pass


# @app.delete(...)
# async def deleteProfile():
#     pass
