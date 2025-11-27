"""
Unit tests for the Producer-Consumer pattern implementation.

Tests cover:
- Thread synchronization and blocking behavior
- Graceful shutdown mechanisms
- Data integrity (source to destination transfer)
- Edge cases and error conditions
"""

import unittest
import threading
import time
from queue import Queue
from threading import Event

from producer_consumer.producer import Producer
from producer_consumer.consumer import Consumer


class TestProducer(unittest.TestCase):
    """Tests for the Producer class."""
    
    def setUp(self):
        self.queue: Queue = Queue(maxsize=5)
        self.stop_event = Event()

    def test_producer_with_source_container(self):
        """Verify producer reads from source container correctly."""
        source = ["item1", "item2", "item3"]
        producer = Producer(self.queue, self.stop_event, 1, source=source)
        
        thread = threading.Thread(target=producer.run)
        thread.start()
        thread.join(timeout=5)
        
        self.assertEqual(producer.get_items_produced(), 3)
        self.assertEqual(self.queue.qsize(), 3)

    def test_producer_stops_when_source_exhausted(self):
        """Verify producer stops automatically when source is empty."""
        source = ["single_item"]
        producer = Producer(self.queue, self.stop_event, 1, source=source)
        
        thread = threading.Thread(target=producer.run)
        thread.start()
        thread.join(timeout=2)
        
        self.assertFalse(thread.is_alive())
        self.assertEqual(producer.get_items_produced(), 1)

    def test_producer_respects_stop_event(self):
        """Verify producer stops when stop_event is set."""
        producer = Producer(self.queue, self.stop_event, 1, source=None)
        
        thread = threading.Thread(target=producer.run)
        thread.start()
        
        time.sleep(0.5)
        self.stop_event.set()
        
        thread.join(timeout=2)
        self.assertFalse(thread.is_alive(), "Producer thread should have stopped")

    def test_producer_blocks_on_full_queue(self):
        """Verify producer waits when queue is full."""
        # Pre-fill the queue
        for i in range(5):
            self.queue.put(f"pre-fill-{i}")
        
        source = ["blocked_item"]
        producer = Producer(self.queue, self.stop_event, 1, source=source)
        
        thread = threading.Thread(target=producer.run)
        thread.start()
        
        # Producer should be blocked
        time.sleep(1)
        self.assertTrue(thread.is_alive())
        self.assertTrue(self.queue.full())
        self.assertEqual(producer.get_items_produced(), 0)
        
        # Unblock by consuming one item
        self.queue.get()
        time.sleep(0.5)
        
        # Signal stop
        self.stop_event.set()
        thread.join(timeout=2)


class TestConsumer(unittest.TestCase):
    """Tests for the Consumer class."""
    
    def setUp(self):
        self.queue: Queue = Queue(maxsize=5)
        self.stop_event = Event()

    def test_consumer_stores_to_destination(self):
        """Verify consumer stores items in destination container."""
        destination = []
        consumer = Consumer(self.queue, self.stop_event, 1, destination=destination)
        
        # Pre-fill queue with items
        items = ["item1", "item2", "item3"]
        for item in items:
            self.queue.put(item)
        
        thread = threading.Thread(target=consumer.run)
        thread.start()
        
        time.sleep(1)
        self.stop_event.set()
        thread.join(timeout=2)
        
        self.assertEqual(len(destination), 3)
        self.assertEqual(set(destination), set(items))

    def test_consumer_waits_on_empty_queue(self):
        """Verify consumer waits when queue is empty."""
        consumer = Consumer(self.queue, self.stop_event, 1)
        
        thread = threading.Thread(target=consumer.run)
        thread.start()
        
        # Consumer should be blocked waiting
        time.sleep(1)
        self.assertTrue(thread.is_alive())
        self.assertEqual(consumer.get_items_consumed(), 0)
        
        # Add an item
        self.queue.put("test_item")
        time.sleep(0.5)
        
        self.stop_event.set()
        thread.join(timeout=2)
        
        self.assertEqual(consumer.get_items_consumed(), 1)

    def test_consumer_drains_queue_before_stopping(self):
        """Verify consumer processes remaining items after stop signal."""
        destination = []
        consumer = Consumer(self.queue, self.stop_event, 1, destination=destination)
        
        # Add items to queue
        for i in range(3):
            self.queue.put(f"item-{i}")
        
        thread = threading.Thread(target=consumer.run)
        thread.start()
        
        # Set stop immediately
        self.stop_event.set()
        thread.join(timeout=5)
        
        # Consumer should have processed all items
        self.assertEqual(len(destination), 3)
        self.assertTrue(self.queue.empty())


class TestProducerConsumerIntegration(unittest.TestCase):
    """Integration tests for Producer-Consumer pattern."""
    
    def setUp(self):
        self.queue: Queue = Queue(maxsize=5)
        self.stop_event = Event()

    def test_data_integrity_single_producer_single_consumer(self):
        """Verify all items transfer from source to destination correctly."""
        source = [f"data-{i}" for i in range(10)]
        destination = []
        
        producer = Producer(self.queue, self.stop_event, 1, source=source)
        consumer = Consumer(self.queue, self.stop_event, 1, destination=destination)
        
        p_thread = threading.Thread(target=producer.run)
        c_thread = threading.Thread(target=consumer.run)
        
        p_thread.start()
        c_thread.start()
        
        # Wait for producer to finish
        p_thread.join(timeout=5)
        
        # Signal consumer to stop after queue is drained
        time.sleep(0.5)
        self.stop_event.set()
        c_thread.join(timeout=5)
        
        # Verify data integrity
        self.assertEqual(len(destination), len(source))
        self.assertEqual(set(destination), set(source))

    def test_data_integrity_multiple_producers_consumers(self):
        """Verify data integrity with multiple producers and consumers."""
        # Prepare source data for two producers
        source1 = [f"p1-data-{i}" for i in range(5)]
        source2 = [f"p2-data-{i}" for i in range(5)]
        destination = []
        
        producer1 = Producer(self.queue, self.stop_event, 1, source=source1)
        producer2 = Producer(self.queue, self.stop_event, 2, source=source2)
        consumer1 = Consumer(self.queue, self.stop_event, 1, destination=destination)
        consumer2 = Consumer(self.queue, self.stop_event, 2, destination=destination)
        
        threads = [
            threading.Thread(target=producer1.run),
            threading.Thread(target=producer2.run),
            threading.Thread(target=consumer1.run),
            threading.Thread(target=consumer2.run),
        ]
        
        for t in threads:
            t.start()
        
        # Wait for producers
        threads[0].join(timeout=5)
        threads[1].join(timeout=5)
        
        # Allow consumers to drain queue
        time.sleep(0.5)
        self.stop_event.set()
        
        threads[2].join(timeout=5)
        threads[3].join(timeout=5)
        
        # Verify all items transferred
        all_source_items = set(source1 + source2)
        self.assertEqual(len(destination), 10)
        self.assertEqual(set(destination), all_source_items)

    def test_graceful_shutdown(self):
        """Verify clean shutdown with no data loss."""
        source = [f"item-{i}" for i in range(8)]
        destination = []
        
        producer = Producer(self.queue, self.stop_event, 1, source=source)
        consumer = Consumer(self.queue, self.stop_event, 1, destination=destination)
        
        p_thread = threading.Thread(target=producer.run)
        c_thread = threading.Thread(target=consumer.run)
        
        p_thread.start()
        c_thread.start()
        
        # Wait for completion
        p_thread.join(timeout=10)
        
        time.sleep(0.5)
        self.stop_event.set()
        
        c_thread.join(timeout=5)
        
        # Verify no data loss
        self.assertFalse(p_thread.is_alive())
        self.assertFalse(c_thread.is_alive())
        self.assertTrue(self.queue.empty())
        self.assertEqual(len(destination), len(source))

    def test_throughput_consistency(self):
        """Verify items produced equals items consumed."""
        source = [f"throughput-{i}" for i in range(15)]
        destination = []
        
        producer = Producer(self.queue, self.stop_event, 1, source=source)
        consumer = Consumer(self.queue, self.stop_event, 1, destination=destination)
        
        p_thread = threading.Thread(target=producer.run)
        c_thread = threading.Thread(target=consumer.run)
        
        p_thread.start()
        c_thread.start()
        
        p_thread.join(timeout=10)
        time.sleep(0.5)
        self.stop_event.set()
        c_thread.join(timeout=5)
        
        self.assertEqual(producer.get_items_produced(), consumer.get_items_consumed())
        self.assertEqual(producer.get_items_produced(), len(source))


if __name__ == '__main__':
    unittest.main()
