
from flask import Flask,  Response
import json
import os

app = Flask(__name__)

@app.route('/api/v1.0/students', methods = ['GET'])
def students ():
    student_list = [
        {
            'name':'Joaquim',
            'country':'Angola',
            'city':'Luanda',
            'skills':['HTML', 'CSS','JavaScript','Python', 'MySQL']
        },
        {
            'name':'David',
            'country':'UK',
            'city':'London',
            'skills':['Python','MongoDB']
        },
        {
            'name':'Alberto',
            'country':'Sweden',
            'city':'Stockholm',
            'skills':['Java','C#']
        },
        
        {
            'name':'Jose',
            'country':'Brazil',
            'city':'Ceara', 
            'skills':['Matematica', 'Geografia']
                
        }
    ]
    return Response(json.dumps(student_list), mimetype='application/json')


if __name__ == '__main__':
    # para implantação
    # para que funcione tanto em produção quanto em desenvolvimento
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.1', port=port)