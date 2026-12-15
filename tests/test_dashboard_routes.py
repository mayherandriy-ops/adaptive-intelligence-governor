import unittest
from http.server import HTTPServer
from threading import Thread
from urllib.request import urlopen
from urllib.error import HTTPError
from dashboard_server import handler

class DashboardRoutesTests(unittest.TestCase):
    def test_querystring_and_favicon(self):
        server=HTTPServer(("127.0.0.1",0),handler(".aig-test-nonexistent"))
        th=Thread(target=server.serve_forever,daemon=True);th.start()
        try:
            root="http://127.0.0.1:"+str(server.server_port)
            with urlopen(root+"/?utm_source=chatgpt.com",timeout=3) as res:
                self.assertEqual(res.status,200)
                self.assertIn(b"AIG Governor",res.read())
            with urlopen(root+"/api/status?cache=none",timeout=3) as res:
                self.assertEqual(res.status,200)
                self.assertIn(b"execution",res.read())
            with urlopen(root+"/favicon.ico",timeout=3) as res:
                self.assertEqual(res.status,204)
            with self.assertRaises(HTTPError) as e:
                urlopen(root+"/other",timeout=3)
            self.assertEqual(e.exception.code,404)
        finally:
            server.shutdown();server.server_close();th.join(timeout=3)
