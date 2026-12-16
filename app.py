from fastapi import FastAPI
app=FastAPI(title='NLP2Code')
@app.get('/api/health')
def h(): return {'status':'ok','node':'NLP2Code'}
