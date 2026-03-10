from __future__ import annotations

import json
import socket
import time
from dataclasses import dataclass


@dataclass
class FeedEvent:
    ts: float
    fair: float
    best_bid: float
    best_ask: float


def replay_events(events: list[FeedEvent], host: str = "127.0.0.1", port: int = 9999, delay: float = 0.0) -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        for ev in events:
            payload = json.dumps(ev.__dict__).encode("utf-8")
            sock.sendto(payload, (host, port))
            if delay > 0:
                time.sleep(delay)
    finally:
        sock.close()
