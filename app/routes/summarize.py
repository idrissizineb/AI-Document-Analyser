from fastapi import APIRouter

from app.schemas.summary import SummaryRequest, SummaryResponse
from app.services.summarizer import summarize_text

router=APIRouter()

#summarize the pdf
@router.post('/summarize', response_model= SummaryResponse)
def create_summary(request: SummaryRequest): #request is an object instance of th e class
    summary=summarize_text(request.text) #we accessed an attribut of the object 

    return SummaryResponse(summary=summary)#we accessed an attribut of the object summary