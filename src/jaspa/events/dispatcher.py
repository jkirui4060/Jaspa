class EventDispatcher:
    def __init__(self):
        self._subscribers = {}

    def subscribe(self, topic, handler):
        if topic not in self._subscribers:
            self._subscribers[topic] = []
        self._subscribers[topic].append(handler)

    def unsubscribe(self, topic, handler):
        if topic in self._subscribers:
            if handler in self._subscribers[topic]:
                self._subscribers[topic].remove(handler)

    def publish(self, topic, event):
        if topic in self._subscribers:
            for handler in self._subscribers[topic]:
                handler(event)

    def clear(self):
        self._subscribers.clear()
