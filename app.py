#we created a virtual environment through python -m venv venv_price in the terminal 
from fastapi import FastAPI
from domain.domain import ApartmentRequest, ApartmentResponse
from service.apartment_service import ApartmentService

price_app = FastAPI()

apartment_service_instance = ApartmentService()

@price_app.post("/predict")
async def predict_price(request: ApartmentRequest)-> ApartmentResponse:
    return apartment_service_instance.predict_price(request=request)
