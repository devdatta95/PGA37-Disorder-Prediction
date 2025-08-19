import requests
import json

url = "http://127.0.0.1:8080/api/prediction"

payload = json.dumps({
  "Gender": 1,
  "Age": 30,
  "Occupation": 1,
  "Sleep Duration": 3.6,
  "Quality of Sleep": 2,
  "Physical Activity Level": 75,
  "Stress Level": 9,
  "BMI Category": 0,
  "Heart Rate": 40,
  "Daily Steps": 200,
  "systolic_bp": 190,
  "diastolic_bp": 30
})
headers = {
  'Content-Type': 'application/json'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)
