import requests
import json
import logging
import pytest

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_request(url, headers=None):
    logging.info(f"Sending GET request to {url} with headers {headers}")
    response = requests.get(url, headers=headers)
    logger.info(f"GET Request to {url} with headers {headers}")
    pretty_response = json.dumps(response.json(), indent=4)
    print(pretty_response)
    logging.info(f"Received response: {pretty_response}")
    print(response.status_code)
    return response

def post_request(url, payload, headers=None):
    logging.info(f"Sending POST request to {url} with payload {payload} and headers {headers}")
    response = requests.post(url, json=payload, headers=headers)
    logger.info(f"POST Request to {url} with payload {payload} and headers {headers}")
    pretty_response = json.dumps(response.json(), indent=4)
    print(pretty_response)
    logging.info(f"Received response: {pretty_response}")
    print(response.status_code)
    return response

def delete_request(url, headers=None):
    logging.info(f"Sending DELETE request to {url} with headers {headers}")
    response = requests.delete(url, headers=headers)
    logger.info(f"DELETE Request to {url} with headers {headers}")
    pretty_response = json.dumps(response.json(), indent=4)
    print(pretty_response)
    logging.info(f"Received response: {pretty_response}")
    print(response.status_code)
    return response

def put_request(url, payload, headers=None):
    logging.info(f"Sending PUT request to {url} with payload {payload} and headers {headers}")
    response = requests.put(url, json=payload, headers=headers)
    logger.info(f"PUT Request to {url} with payload {payload} and headers {headers}")
    pretty_response = json.dumps(response.json(), indent=4)
    print(pretty_response)
    logging.info(f"Received response: {pretty_response}")
    print(response.status_code)
    return response

def patch_request(url, payload, headers=None):
    logging.info(f"Sending PATCH request to {url} with payload {payload} and headers {headers}")
    response = requests.patch(url, json=payload, headers=headers)
    logger.info(f"PATCH Request to {url} with payload {payload} and headers {headers}")
    pretty_response = json.dumps(response.json(), indent=4)
    print(pretty_response)
    logging.info(f"Received response: {pretty_response}")
    print(response.status_code)
    return response

def assert_status_code(response, expected_status_code):
    assert response.status_code == expected_status_code, f"Expected status code {expected_status_code}, but got {response.status_code}"    