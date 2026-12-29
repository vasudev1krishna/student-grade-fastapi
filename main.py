from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class Student(BaseModel):
  name:str
  maths:int
  science:int
  english:int
@app.post("/grade_calculator")
def grade_calculator(student : Student):
  total = student.maths+student.science+student.english
  percentage = (total/300)*100
  return { "name": student.name.
           "total": total,
           "percentage":percentage}
