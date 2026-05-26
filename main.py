from fastapi import FastAPI
from schema import DiagnoseRequests, DiagnoseResponse, ConsultRequests, ConsultResponse


app = FastAPI()

@app.get("/")
def root():
    return {"message":'Иштеп жатат' }

@app.post('/diagnose')
def diagnose(request: DiagnoseRequests):
    return DiagnoseResponse(
        diagnosis=f'{request.crop} текшеридип жатат',
        confidence='орточо',
        treatment=['дарылар1'],
        prevention=['алдын алыныз'],
        urgency='шашылбай эле турун'

    )

@app.post('/consult')
def consult(request: ConsultRequests):
    return ConsultResponse(
        answer=f'Суроо бер: {request.question}',
        tips=['Совет1','Совет2']
    )