import logging
import random
import threading
import time
from queue import Queue, Full
from threading import Event
from typing import Any, List, Optional

logger = logging.getLogger(__name__)


class Producer:
    """
    Reads items from a source container and puts them into a shared queue.
    
    Attributes:
        queue: Shared thread-safe queue.
        stop_event: Signal to stop producing.
        producer_id: Unique identifier.
        source: Source container to read items from.
        items_produced: Count of successfully produced items.
    """
    
    def __init__(
        self,
        queue: Queue[Any],
        stop_event: Event,
        producer_id: int,
        source: Optional[List[Any]] = None
    ):
        """Initialize the Producer."""
        self.queue = queue
        self.stop_event = stop_event
        self.producer_id = producer_id
        self.source = source
        self.items_produced = 0
        self._lock = threading.Lock()

    def run(self) -> int:
        """Main loop for the producer."""
        logger.info(f"Producer {self.producer_id} started.")
        
        if self.source is not None:
            self._produce_from_source()
        else:
            self._produce_dynamically()
        
        logger.info(f"Producer {self.producer_id} stopped. Total produced: {self.items_produced}")
        return self.items_produced

    def _produce_from_source(self) -> None:
        """Produce items by reading from the source container."""
        source_index = 0
        
        while not self.stop_event.is_set() and source_index < len(self.source):
            try:
                item = self.source[source_index]
                
                self.queue.put(item, timeout=1.0)
                
                with self._lock:
                    self.items_produced += 1
                
                logger.info(f"Producer {self.producer_id} produced: {item}")
                source_index += 1
                
            except Full:
                continue
            except Exception as e:
                logger.error(f"Producer {self.producer_id} encountered an error: {e}")

    def _produce_dynamically(self) -> None:
        """Produce items dynamically (for demo/testing purposes)."""
        item_count = 0
        
        while not self.stop_event.is_set():
            try:
                # Simulate work
                time.sleep(random.uniform(0.1, 0.5))
                
                item = f"Item-{self.producer_id}-{item_count}"
                
                self.queue.put(item, timeout=1.0)
                
                with self._lock:
                    self.items_produced += 1
                
                logger.info(f"Producer {self.producer_id} produced: {item}")
                item_count += 1
                
            except Full:
                continue
            except Exception as e:
                logger.error(f"Producer {self.producer_id} encountered an error: {e}")

    def get_items_produced(self) -> int:
        """Thread-safe getter for items produced count."""
        with self._lock:
            return self.items_produced
