import unittest
from socialgrid import SocialGridClient, SocialGridError


class TestSocialGridClient(unittest.TestCase):
    def test_healthz_live(self):
        client = SocialGridClient()
        res = client.healthz()
        self.assertTrue(res.get("ok"))

    def test_missing_key_raises(self):
        client = SocialGridClient(api_key="")
        with self.assertRaises(SocialGridError) as ctx:
            client.ig_profile("nike")
        self.assertEqual(ctx.exception.status, 401)


if __name__ == "__main__":
    unittest.main()
