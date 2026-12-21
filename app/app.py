from fastapi import FastAPI, Path, Query
from fastapi import HTTPException
from fastapi.responses import JSONResponse
from schema.user_input import raw_data_val
from schema.pred_response import prediction_val
from core.preprocess_input import process_data
from core.predict import predict_model,load_model,MODEL_VERSION

app = FastAPI()

@app.get('/')
def home():
    return {'message':'Premimum prediction API'}

@app.get('/health')
def get_health():
    return {
        'status':'Ok',
        'version':MODEL_VERSION,
        'model_loaded':load_model() is not None
    }

@app.post('/predict',response_model=prediction_val)
def predict(data:raw_data_val):
    try:
        df = process_data(data)
        prediction,probabilities,class_probabilities = predict_model(df)
        
        return JSONResponse(
            status_code=200,
            content={
                    'predicted_category': str(prediction),
                    'confidence': float(max(probabilities)),
                    'class_probabilities': class_probabilities,
            },
        )
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))

