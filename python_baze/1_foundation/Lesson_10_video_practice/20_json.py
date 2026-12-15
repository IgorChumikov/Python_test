# 02:47:22 — json

import json

text = '{"language": "Python", "active": true}'
data = json.loads(text)
print(data["language"])
print(json.dumps(data))

# Подсказка: Добавь в JSON поле lessons со значением 3 и выведи его.
