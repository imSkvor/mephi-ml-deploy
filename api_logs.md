```bash
(ml_deploy) user@WIN-16EG230LBUA:~/dev/mag/ml_deploy$ $ curhttp://localhost:5000/health                                                                        
{"status":"healthy"}
(ml_deploy) user@WIN-16EG230LBUA:~/dev/mag/ml_deploy$ curl -X POST http://localhost:5000/predict   -H "Content-Type: application/json"   -d '{
    "LIMIT_BAL": 20000,
    "SEX": 1,
    "EDUCATION": 2,
    "MARRIAGE": 1,
    "AGE": 25,
    "PAY_0": -1,
    "PAY_2": -1,
    "PAY_3": -1,
    "PAY_4": -1,
    "PAY_5": -1,
    "PAY_6": -1,
    "BILL_AMT1": 0,
    "BILL_AMT2": 0,
    "BILL_AMT3": 0,
    "BILL_AMT4": 0,
    "BILL_AMT5": 0,
    "BILL_AMT6": 0,
    "PAY_AMT1": 0,
    "PAY_AMT2": 0,
    "PAY_AMT3": 0,
    "PAY_AMT4": 0,
    "PAY_AMT5": 0,
    "PAY_AMT6": 0
  }'
{"model_version":"v1","prediction":0,"probability":0.14223364058359728}
```

```bash
(ml_deploy) user@WIN-16EG230LBUA:~/dev/mag/ml_deploy$ sudo docker run -p 5000:5000 credit-ml-api
[sudo] password for user: 
 * Serving Flask app 'api'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://172.17.0.2:5000
Press CTRL+C to quit
172.17.0.1 - - [14/Jun/2026 19:12:33] "GET /health HTTP/1.1" 200 -
172.17.0.1 - - [14/Jun/2026 19:12:40] "POST /predict HTTP/1.1" 200 -
```

`DockerHub` у меня отказывается загружаться вообще. Локально образ нормально работает, не знаю как такое сдавать
