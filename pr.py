'''
# переходим в папку проекта
cd C:\Users\Username\Desktop\lesson5

# создаём виртуальную среду
python -m venv venv 


.\venv/Scripts\Activate

pip intall requests
pip install numpy==1.26.0  #установка конкретной версии

pip freeze > requirements.txt  #сохранить список установлекнных пакетов
pip install -r requirements.txt  #установить их заново

deactivate

'''

from datetime import datetime
print(datetime.now())

import math
print(math.sqrt(16))

import random
print(random.randint(1, 10))

import os
print(os.getcwd())

import json
data = {'name': 'aliya', 'age': 16}
text = json.dumps(data, ensure_ascii=False)
print(text)

