import httpx


class EGramSwarajClient:
    BASE_URL = "https://egramswaraj.gov.in/webservice"

    async def get_planning_data(
        self,
        state_code: int,
        plan_year: int,
        lgd_code: int,
    ):
        url = (
            f"{self.BASE_URL}/"
            f"getLbApprovedActivityData/"
            f"{state_code}/{plan_year}/{lgd_code}"
        )

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/138.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json, text/plain, */*",
            "Connection": "keep-alive",
        }

        timeout = httpx.Timeout(
            connect=20.0,
            read=90.0,
            write=20.0,
            pool=20.0,
        )

        async with httpx.AsyncClient(
            timeout=timeout,
            headers=headers,
            follow_redirects=True,
            http2=False,
        ) as http_client:

            response = await http_client.get(url)

            print("eGramSwaraj URL:", url)
            print("Status:", response.status_code)
            print("Content-Type:", response.headers.get("content-type"))

            response.raise_for_status()

            return response.json()


client = EGramSwarajClient()