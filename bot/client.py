import os
import time
import hmac
import hashlib
import requests

from dotenv import load_dotenv
from bot.logging_config import logger

load_dotenv()


class BinanceClient:

    def __init__(self):

        self.api_key = os.getenv("API_KEY")
        self.secret_key = os.getenv("SECRET_KEY")
        self.base_url = os.getenv("BASE_URL")

        self.headers = {
            "X-MBX-APIKEY": self.api_key
        }

    def _sign(self, params):

        query_string = "&".join(
            [f"{k}={v}" for k, v in params.items()]
        )

        signature = hmac.new(
            self.secret_key.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

        params["signature"] = signature

        return params

    def server_time(self):

        url = f"{self.base_url}/fapi/v1/time"

        response = requests.get(url)

        return response.json()

    def _send_request(self, method, endpoint, params=None):

        try:

            if params is None:
                params = {}

            server_time = self.server_time()["serverTime"]

            params["timestamp"] = server_time
            params["recvWindow"] = 5000

            signed_params = self._sign(params)

            url = f"{self.base_url}{endpoint}"

            logger.info("=" * 50)
            logger.info(f"{method} REQUEST")
            logger.info(f"Endpoint : {endpoint}")
            logger.info(f"Params   : {params}")
            logger.info("=" * 50)

            if method == "GET":
                response = requests.get(
                    url,
                    headers=self.headers,
                    params=signed_params
                )

            elif method == "POST":
                response = requests.post(
                    url,
                    headers=self.headers,
                    params=signed_params
                )

            elif method == "DELETE":
                response = requests.delete(
                    url,
                    headers=self.headers,
                    params=signed_params
                )

            else:
                raise ValueError("Unsupported HTTP Method")

            data = response.json()

            if "code" in data and data["code"] < 0:

                logger.error("=" * 50)
                logger.error("BINANCE API ERROR")
                logger.error(f"HTTP Status : {response.status_code}")
                logger.error(f"Error Code  : {data['code']}")
                logger.error(f"Message     : {data['msg']}")
                logger.error("=" * 50)

            else:

                logger.info("=" * 50)
                logger.info("API RESPONSE")
                logger.info(data)
                logger.info("=" * 50)

            return data

        except requests.exceptions.RequestException as e:

            logger.exception("Network Error")

            return {
                "code": -1,
                "msg": str(e)
            }

        except Exception as e:

            logger.exception("Unexpected Error")

            return {
                "code": -2,
                "msg": str(e)
            }

    def account_info(self):

        return self._send_request(
            "GET",
            "/fapi/v2/account"
        )

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        params = {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity
        }

        return self._send_request(
            "POST",
            "/fapi/v1/order",
            params
        )

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        params = {
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "timeInForce": "GTC",
            "quantity": quantity,
            "price": price
        }

        return self._send_request(
            "POST",
            "/fapi/v1/order",
            params
        )

    def get_order(
        self,
        symbol,
        order_id
    ):

        params = {
            "symbol": symbol,
            "orderId": order_id
        }

        return self._send_request(
            "GET",
            "/fapi/v1/order",
            params
        )

    def get_open_orders(
        self,
        symbol
    ):

        params = {
            "symbol": symbol
        }

        return self._send_request(
            "GET",
            "/fapi/v1/openOrders",
            params
        )

    def cancel_order(
        self,
        symbol,
        order_id
    ):

        params = {
            "symbol": symbol,
            "orderId": order_id
        }

        return self._send_request(
            "DELETE",
            "/fapi/v1/order",
            params
        )

    def place_stop_limit_order(
        self,
        symbol,
        side,
        quantity,
        price,
        stop_price
    ):

        params = {
            "symbol": symbol,
            "side": side,
            "type": "STOP",
            "quantity": quantity,
            "price": price,
            "stopPrice": stop_price,
            "timeInForce": "GTC"
        }   

        return self._send_request(
            "POST",
            "/fapi/v1/order",
            params
        )