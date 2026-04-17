import requests
import json
import logging
import pytest

from src.contants.api_constants import ststus_endpoint, headers ,post_create_new_cart_endpoint
from src.utils.utils import get_request, post_request, assert_status_code, delete_request, put_request, patch_request
from src.helpers.payload_manager import payload 

def test_status():
    response = get_request(ststus_endpoint, headers)
    assert response.status_code == 200
    logging.info(f"GET All Users Response: {response.json()}")

def test_get_all_products():
    response = get_request(ststus_endpoint, headers)
    assert response.status_code == 200
    logging.info(f"GET All Users Response: {response.json()}")

def test_create_new_cart():
    response = post_request(post_create_new_cart_endpoint, payload, headers)
    assert response.status_code == 201
    logging.info(f"POST Create New Cart Response: {response.json()}")    