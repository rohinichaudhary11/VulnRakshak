from pprint import pprint

from backend.scanner.collectors import (
    CookieCollector,
    HeaderCollector,
    HtmlCollector,
    HttpCollector,
    RedirectCollector,
    ResponseTimeCollector,
    SslCollector,
)


def main() -> None:
    with HttpCollector() as http_collector:
        exchange = http_collector.collect(
            "https://google.com"
        )

    collectors = [
        HeaderCollector(),
        CookieCollector(),
        RedirectCollector(),
        HtmlCollector(),
        ResponseTimeCollector(),
        SslCollector(),
    ]

    print("\nHTTP EXCHANGE")
    print("-" * 60)
    print("Requested:", exchange.requested_url)
    print("Final:", exchange.final_url)
    print("Status:", exchange.status_code)
    print("Peer IP:", exchange.peer_ip)
    print("Bytes:", exchange.bytes_read)

    for collector in collectors:
        result = collector.collect(exchange)

        print(f"\n{result.collector.upper()}")
        print("-" * 60)

        pprint(
            result.to_dict(),
            sort_dicts=False,
        )


if __name__ == "__main__":
    main()