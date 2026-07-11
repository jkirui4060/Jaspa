from jaspa.events.dispatcher import EventDispatcher

def test_dispatcher():
    dispatcher = EventDispatcher()
    calls = []
    
    def handler(event):
        calls.append(event)
    
    # Subscribe
    dispatcher.subscribe("test.topic", handler)
    dispatcher.publish("test.topic", "event1")
    assert calls == ["event1"]
    
    # Multiple subscribers
    calls2 = []
    def handler2(event):
        calls2.append(event)
    dispatcher.subscribe("test.topic", handler2)
    dispatcher.publish("test.topic", "event2")
    assert calls == ["event1", "event2"]
    assert calls2 == ["event2"]
    
    # Unsubscribe
    dispatcher.unsubscribe("test.topic", handler)
    dispatcher.publish("test.topic", "event3")
    assert calls == ["event1", "event2"]
    assert calls2 == ["event2", "event3"]
    
    # Clear
    dispatcher.clear()
    dispatcher.publish("test.topic", "event4")
    assert calls2 == ["event2", "event3"]
    print("Test Passed")

if __name__ == "__main__":
    test_dispatcher()
