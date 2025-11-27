import logging
import threading
from queue import Queue, Empty
from threading import Event
from typing import Any, List, Optional

logger = logging.getLogger(__name__)


class Consumer:
    """
    Takes items from a shared queue and stores them in a destination container.
    
    Attributes:
        queue: Shared thread-safe queue.
        stop_event: Signal to stop consuming.
        consumer_id: Unique identifier.
        destination: Container to store consumed items.
        items_consumed: Count of successfully consumed items.
    """
    
    def __init__(
        self,
        queue: Queue[Any],
        stop_event: Event,
        consumer_id: int,
        destination: Optional[List[Any]] = None
    ):
        """Initialize the Consumer."""
        self.queue = queue
        self.stop_event = stop_event
        self.consumer_id = consumer_id
        self.destination = destination if destination is not None else []
        self.items_consumed = 0
        self._lock = threading.Lock()

    def run(self) -> int:
        """Main loop for the consumer."""
        logger.info(f"Consumer {self.consumer_id} started.")
        
        while not self.stop_event.is_set() or not self.queue.empty():
            try:
                item = self.queue.get(timeout=1.0)
                
                with self._lock:
                    self.destination.append(item)
                    self.items_consumed += 1
                
                logger.info(f"Consumer {self.consumer_id} consumed: {item}")
                self.queue.task_done()
                
            except Empty:
                continue
            except Exception as e:
                logger.error(f"Consumer {self.consumer_id} encountered an error: {e}")
        
        logger.info(f"Consumer {self.consumer_id} stopped. Total consumed: {self.items_consumed}")
        return self.items_consumed

    def get_items_consumed(self) -> int:
        """Thread-safe getter for items consumed count."""
        with self._lock:
            return self.items_consumed

    def get_destination(self) -> List[Any]:
        """Thread-safe getter for the destination container contents."""
        with self._lock:
            return list(self.destination)
