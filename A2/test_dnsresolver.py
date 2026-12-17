import contextlib
import io
import unittest
from unittest import mock

import dns.flags
import dns.message
import dns.rrset

import dnsresolver


def answer_response(domain="example.com.", address="93.184.216.34"):
    query = dns.message.make_query(domain, "A")
    response = dns.message.make_response(query)
    response.answer.append(
        dns.rrset.from_text(domain, 300, "IN", "A", address)
    )
    return response


def referral_response():
    query = dns.message.make_query("example.com.", "A")
    response = dns.message.make_response(query)
    response.authority.append(
        dns.rrset.from_text(
            "com.", 172800, "IN", "NS", "ns.example.net."
        )
    )
    return response


class SendDnsQueryTests(unittest.TestCase):
    @mock.patch("dnsresolver.dns.query.udp")
    def test_sends_a_query_over_udp_with_configured_timeout(self, udp):
        udp.return_value = answer_response()

        result = dnsresolver.send_dns_query("192.0.2.1", "example.com")

        sent_query = udp.call_args.args[0]
        self.assertEqual(
            sent_query.question[0].name.to_text(), "example.com."
        )
        self.assertTrue(sent_query.flags & dns.flags.RD)
        udp.assert_called_once_with(
            sent_query, "192.0.2.1", timeout=dnsresolver.TIMEOUT
        )
        self.assertIs(result, udp.return_value)


class ReferralTests(unittest.TestCase):
    @mock.patch("dnsresolver.dns.resolver.resolve")
    def test_resolves_referred_nameserver_with_system_resolver(self, resolve):
        resolve.return_value = dns.rrset.from_text(
            "ns.example.net.", 60, "IN", "A", "192.0.2.53"
        )

        with contextlib.redirect_stdout(io.StringIO()):
            addresses = dnsresolver.extract_next_nameservers(
                referral_response()
            )

        self.assertEqual(addresses, ["192.0.2.53"])
        resolve.assert_called_once_with(
            "ns.example.net", "A", lifetime=dnsresolver.TIMEOUT
        )

    @mock.patch("dnsresolver.extract_next_nameservers")
    @mock.patch("dnsresolver.send_dns_query")
    def test_iterative_lookup_follows_returned_referral(
        self, send, extract
    ):
        send.side_effect = [
            referral_response(),
            answer_response(),
        ]
        extract.return_value = ["192.0.2.53"]

        with (
            mock.patch.object(
                dnsresolver,
                "ROOT_SERVERS",
                {"192.0.2.1": "test root"},
            ),
            contextlib.redirect_stdout(io.StringIO()) as output,
        ):
            result = dnsresolver.iterative_dns_lookup("example.com")

        self.assertEqual(
            [call.args[0] for call in send.call_args_list],
            ["192.0.2.1", "192.0.2.53"],
        )
        self.assertIsNone(result)
        self.assertIn("[SUCCESS]", output.getvalue())


class RecursiveLookupTests(unittest.TestCase):
    @mock.patch("dnsresolver.dns.resolver.resolve")
    def test_recursive_lookup_requests_ns_then_a_records(self, resolve):
        ns_records = dns.rrset.from_text(
            "example.com.", 60, "IN", "NS", "ns.example.net."
        )
        a_records = dns.rrset.from_text(
            "example.com.", 60, "IN", "A", "203.0.113.8"
        )
        resolve.side_effect = [ns_records, a_records]

        with contextlib.redirect_stdout(io.StringIO()) as output:
            result = dnsresolver.recursive_dns_lookup("example.com")

        self.assertIsNone(result)
        self.assertEqual(
            resolve.call_args_list,
            [
                mock.call(
                    "example.com", "NS", lifetime=dnsresolver.TIMEOUT
                ),
                mock.call(
                    "example.com", "A", lifetime=dnsresolver.TIMEOUT
                ),
            ],
        )
        self.assertIn("203.0.113.8", output.getvalue())


if __name__ == "__main__":
    unittest.main()
