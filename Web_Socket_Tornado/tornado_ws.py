import tornado.ioloop
import tornado.web
import tornado.websocket

class WSHandler(tornado.websocket.WebSocketHandler):
    def check_origin(self, origin): return True
    def open(self): print("WS Open")
    def on_message(self, msg): self.write_message(f"Server nhan: {msg}")

app = tornado.web.Application([(r"/ws", WSHandler)])
if __name__ == "__main__":
    app.listen(8888)
    print("Tornado chay tai ws://localhost:8888/ws")
    tornado.ioloop.IOLoop.current().start()