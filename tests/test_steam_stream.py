"""Steam's list of changes over a pretend line (v4.2.7): messages, packed answers, errors."""
from __future__ import annotations

import gzip
import io
import json
import struct
import unittest

import test_000_key_isolation  # noqa: F401
from steam_idle import steam_stream as ss


def message(kind: int, body: bytes = b"", head: bytes = b"") -> bytes:
    return struct.pack("<II", kind | ss.PROTO_BIT, len(head)) + head + body


def packed(*messages: bytes, zipped: bool = True) -> bytes:
    raw = b"".join(struct.pack("<I", len(m)) + m for m in messages)
    if not zipped:
        return message(ss.E_MULTI, ss.block(2, raw))
    return message(ss.E_MULTI, ss.number(1, len(raw)) + ss.block(2, gzip.compress(raw)))


def sent_kind(data: bytes) -> int:
    return struct.unpack_from("<I", data)[0] & ~ss.PROTO_BIT


def body_of(data: bytes) -> dict:
    return ss.read_fields(data[8 + struct.unpack_from("<I", data, 4)[0]:])


LOGON_OK = message(ss.E_LOGON_ANSWER, ss.number(1, 1), ss.fixed64(1, 77) + ss.number(2, 5))


class Line:
    """Answers every question of the kind it has answers for."""

    def __init__(self, answers: dict[int, list[bytes]]) -> None:
        self.answers = {ss.E_LOGON: [LOGON_OK], **answers}
        self.sent: list[bytes] = []
        self.inbox: list[bytes] = []
        self.closed = False

    def send(self, data: bytes) -> None:
        self.sent.append(data)
        self.inbox += self.answers.pop(sent_kind(data), [])

    def receive(self, _timeout: float) -> bytes:
        if not self.inbox:
            raise TimeoutError("timed out")
        return self.inbox.pop(0)

    def close(self) -> None:
        self.closed = True


def stream(answers: dict[int, list[bytes]]) -> tuple[ss.SteamStream, Line]:
    line = Line(answers)
    return ss.SteamStream.open(connect=lambda *_a: line, servers=lambda: [("a.steamserver.net", 443)]), line


class WireTest(unittest.TestCase):
    def test_numbers_and_blocks(self) -> None:
        for value in (0, 1, 127, 128, 300, 2**63):
            self.assertEqual(ss.read_fields(ss.number(3, value)), {3: [value]})
        self.assertEqual(ss.read_fields(ss.block(2, b"ab") + ss.fixed64(1, 9)), {2: [b"ab"], 1: [9]})

    def test_broken_messages_are_refused(self) -> None:
        for data in (b"\x08", b"\x12\x05ab", b"\x0b", b"\x08" + b"\xff" * 12):
            with self.assertRaises(ss.StreamError):
                ss.read_fields(data)

    def test_broken_packages_are_refused(self) -> None:
        for data in (b"", b"\0\0\0\0\0", b"\0\0\0\0\x00a\0\x02b\0\1", b"\0\0\0\0\x00a\0\x63b\0", b"\0\0\0\0" + b"\0a\0" * 40):
            with self.assertRaises(ss.StreamError):
                ss.read_package(data)


class StreamTest(unittest.TestCase):
    def test_signs_in_without_an_account(self) -> None:
        _stream, line = stream({})
        self.assertEqual([sent_kind(m) for m in line.sent], [ss.E_HELLO, ss.E_LOGON])
        self.assertEqual(set(body_of(line.sent[1])), {1, 6, 7})      # protocol, language, system: no name, no password
        head = ss.read_fields(line.sent[1][8:8 + struct.unpack_from("<I", line.sent[1], 4)[0]])
        self.assertEqual(head[1], [ss.ANONYMOUS])

    def test_changes_from_a_packed_answer(self) -> None:
        answer = ss.number(1, 900) + ss.block(4, ss.number(1, 12)) + ss.block(4, ss.number(1, 11)) + ss.block(5, ss.number(1, 7))
        s, line = stream({ss.E_CHANGES: [packed(message(1234), message(ss.E_CHANGES_ANSWER, answer))]})
        self.assertEqual(s.changes(800), ss.Changes(900, [11, 12], [7]))
        self.assertEqual(body_of(line.sent[-1])[1], [800])

    def test_too_long_ago(self) -> None:
        for tag, lost in ((3, (True, True)), (6, (False, True)), (7, (True, False))):
            s, _line = stream({ss.E_CHANGES: [message(ss.E_CHANGES_ANSWER, ss.number(1, 9) + ss.number(tag, 1))]})
            got = s.changes(1)
            self.assertEqual((got.packages_lost, got.apps_lost), lost)

    def test_packages_in_two_parts_with_an_odd_one(self) -> None:
        good = b"\0\0\0\0\0" + b"10\0" + b"\2packageid\0" + struct.pack("<i", 10) + b"\x08\x08"
        first = ss.block(3, ss.number(1, 10) + ss.block(5, good)) + ss.block(3, ss.number(1, 11) + ss.block(5, b"\0\0\0\0\1")) + ss.number(6, 1)
        second = ss.number(4, 12)
        s, _line = stream({ss.E_PRODUCTS: [packed(message(ss.E_PRODUCTS_ANSWER, first), zipped=False),
                                           message(ss.E_PRODUCTS_ANSWER, second)]})
        self.assertEqual(list(s.packages([10, 11, 12])), [([{"packageid": 10}], 2)])

    def test_questions_stop_when_asked_to(self) -> None:
        s, line = stream({})
        self.assertEqual(list(s.packages(range(1, 600), lambda: False)), [])
        self.assertEqual(len(line.sent), 2)

    def test_errors_become_one_kind(self) -> None:
        s, line = stream({})
        with self.assertRaises(ss.StreamError):
            s.changes(1)                                 # no answer
        line.inbox = [message(ss.E_LOGGED_OFF)]
        with self.assertRaisesRegex(ss.StreamError, "signed out"):
            s.changes(1)
        line.inbox = [message(ss.E_MULTI, ss.number(1, 5) + ss.block(2, b"no gzip"))]
        with self.assertRaises(ss.StreamError):
            s.changes(1)

    def test_next_server_when_one_refuses(self) -> None:
        lines = [Line({ss.E_LOGON: [message(ss.E_LOGON_ANSWER, ss.number(1, 20))]}), Line({})]
        used = []

        def connect(host: str, port: int, _timeout: float) -> Line:
            used.append((host, port))
            return lines[len(used) - 1]

        ss.SteamStream.open(connect=connect, servers=lambda: [("a.steamserver.net", 443), ("b.steamserver.net", 443)])
        self.assertEqual((len(used), lines[0].closed, lines[1].closed), (2, True, False))


class ServerListTest(unittest.TestCase):
    @staticmethod
    def opener(rows):
        return lambda _request, timeout: io.BytesIO(json.dumps({"response": {"serverlist": rows}}).encode())

    def test_only_steam_and_port_443_first(self) -> None:
        rows = [{"endpoint": "a.steamserver.net:27018", "type": "websockets", "wtd_load": 1},
                {"endpoint": "evil.example.com:443", "type": "websockets", "wtd_load": 0},
                {"endpoint": "c.steamserver.net:443", "type": "websockets", "wtd_load": 9},
                {"endpoint": "b.steamserver.net:443", "type": "websockets", "wtd_load": 3},
                {"endpoint": "d.steamserver.net:443", "type": "netfilter", "wtd_load": 0}]
        self.assertEqual(ss.find_servers(self.opener(rows)),
                         [("b.steamserver.net", 443), ("c.steamserver.net", 443), ("a.steamserver.net", 27018)])

    def test_an_odd_answer_is_an_error(self) -> None:
        for rows in ([], [5], None):
            with self.assertRaises(ss.StreamError):
                ss.find_servers(self.opener(rows))


if __name__ == "__main__":
    unittest.main()
