from urllib.parse import urlparse, parse_qs
def parse_url(url):

    try:
        result = urlparse(url.strip())

        if result.scheme not in ["http", "https"]:
            raise ValueError("Only HTTP and HTTPS are supported")

        if not result.hostname:
            raise ValueError("Hostname is missing")

        port = result.port

        if port is None:
            if result.scheme == "https":
                port = 443
            else:
                port = 80

        parameters = parse_qs(
            result.query,
            keep_blank_values=True
        )

        return {
            "Scheme": result.scheme,
            "Hostname": result.hostname,
            "Port": port,
            "Path": result.path or "/",
            "Query": result.query,
            "Parameters": parameters,
            "Fragment": result.fragment
        }

    except ValueError as error:
        print("Error:", error)
        return None