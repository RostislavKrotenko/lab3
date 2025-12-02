# Keyword Search in SmartEnergy OWL Ontology

Цей консольний застосунок дозволяє виконувати пошук за ключовими словами в OWL-онтології SmartEnergy.  
Пошук відбувається у URI ресурсів, `rdfs:label`, `rdfs:comment`, а також виводяться основні зв’язки (контекст).

---

## 1. Вимоги

- **Python 3.8+**
- **rdflib**
- Файл онтології **smartenergy.owl** у тій самій директорії, що й скрипт

### Перевірка версії Python

```bash
python3 --version
```

---

## 2. Встановлення залежностей

Встановити бібліотеку `rdflib`:

```bash
pip3 install rdflib
```

---

## 3. Структура файлів

Усі файли мають бути розміщені в одній директорії, наприклад:

```text
lab3/
  ├─ ontology_search.py
  └─ smartenergy.owl
```

- `ontology_search.py` — Python-скрипт для пошуку  
- `smartenergy.owl` — OWL-онтологія SmartEnergy

---

## 4. Запуск програми

Перейдіть у директорію:

```bash
cd /path/to/lab3
```

Запустіть скрипт:

```bash
python3 ontology_search.py
```

Після запуску програма виведе приблизно таке:

```text
Ontology loaded. Number of triples in graph: NNN

Keyword search in OWL ontology.
Enter a keyword or phrase (or 'exit' to quit).
Search>
```

---

## 5. Використання програми

Уведіть ключове слово або фразу, наприклад:

```text
Search> network
Search> DoS
Search> injection
Search> кібер
Search> загроз
```

Програма виконує пошук збігів у:

- URI ресурсу
- `rdfs:label`
- `rdfs:comment`

Для кожного знайденого ресурсу виводяться:

- скорочений URI
- усі доступні `rdfs:label`
- значення `rdf:type`
- `rdfs:comment`
- до 10 контекстних властивостей (зв’язків з іншими сутностями)

Для виходу з програми введіть:

```text
Search> exit
```
