import requests

PARAMS = {
    # count of quiz questions to be returned by API call
    "amount": 10,
    # type can be either "boolean" for True/False questions or "multiple" for multiple choice questions
    "type": "boolean"
}

def get_question_data():
    """Returns a list dictionaries representing quiz questions, answers and associated data. Quiz data is sourced from an external API"""
    response = requests.get(url="https://opentdb.com/api.php?amount=10&type=boolean", params=PARAMS)
    response.raise_for_status()
    return response.json()["results"]

question_data = get_question_data()
