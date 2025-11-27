import logging
import time
from queue import Queue
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from typing import List, Any

from producer_consumer.producer import Producer
from producer_consumer.consumer import Consumer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(threadName)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def run_producer_consumer(
    source_data: List[Any],
    queue_size: int = 5,
    num_producers: int = 1,
    num_consumers: int = 1,
    timeout_seconds: float = 10.0
) -> List[Any]:
    """
    Run the producer-consumer pipeline.
    
    Args:
        source_data: Items to process.
        queue_size: Max queue size.
        num_producers: Number of producer threads.
        num_consumers: Number of consumer threads.
        timeout_seconds: Max runtime.
    
    Returns:
        List of consumed items.
    """
    shared_queue: Queue[Any] = Queue(maxsize=queue_size)
    stop_event = Event()
    destination: List[Any] = []
    
    # Split source data among producers
    chunk_size = len(source_data) // num_producers if num_producers > 0 else len(source_data)
    
    producers: List[Producer] = []
    consumers: List[Consumer] = []
    
    with ThreadPoolExecutor(max_workers=num_producers + num_consumers) as executor:
        # Submit Producer tasks
        for i in range(num_producers):
            start_idx = i * chunk_size
            end_idx = start_idx + chunk_size if i < num_producers - 1 else len(source_data)
            producer_source = source_data[start_idx:end_idx]
            
            producer = Producer(shared_queue, stop_event, i + 1, source=producer_source)
            producers.append(producer)
            executor.submit(producer.run)

        # Submit Consumer tasks (all share the same destination)
        for i in range(num_consumers):
            consumer = Consumer(shared_queue, stop_event, i + 1, destination=destination)
            consumers.append(consumer)
            executor.submit(consumer.run)

        # Wait for all producers to finish or timeout
        start_time = time.time()
        while time.time() - start_time < timeout_seconds:
            # Check if all producers have finished producing from their sources
            all_produced = all(
                p.get_items_produced() >= len(p.source) if p.source else False
                for p in producers
            )
            if all_produced and shared_queue.empty():
                break
            time.sleep(0.1)
        
        # Signal stop and wait for consumers to drain the queue
        logger.info("Initiating graceful shutdown...")
        stop_event.set()
    
    return destination


def main():
    """
    Orchestrates the Producer-Consumer application.
    """
    # Configuration
    QUEUE_SIZE = 5
    NUM_PRODUCERS = 2
    NUM_CONSUMERS = 2
    RUNTIME_SECONDS = 10

    # Source container with items to transfer
    source_data = [f"Data-{i}" for i in range(20)]

    logger.info("=" * 60)
    logger.info("Starting Producer-Consumer Application")
    logger.info("=" * 60)
    logger.info(f"Configuration: {NUM_PRODUCERS} producers, {NUM_CONSUMERS} consumers")
    logger.info(f"Queue size: {QUEUE_SIZE}, Runtime: {RUNTIME_SECONDS}s")
    logger.info(f"Source items: {len(source_data)}")
    logger.info("=" * 60)

    # Run the producer-consumer pipeline
    destination = run_producer_consumer(
        source_data=source_data,
        queue_size=QUEUE_SIZE,
        num_producers=NUM_PRODUCERS,
        num_consumers=NUM_CONSUMERS,
        timeout_seconds=RUNTIME_SECONDS
    )

    # Summary
    logger.info("=" * 60)
    logger.info("Application Summary")
    logger.info("=" * 60)
    logger.info(f"Source items:      {len(source_data)}")
    logger.info(f"Destination items: {len(destination)}")
    logger.info("=" * 60)
    
    # Verify data integrity
    if len(destination) == len(source_data):
        logger.info("✓ All items successfully transferred from source to destination!")
    else:
        logger.warning(f"⚠ Item count mismatch: expected {len(source_data)}, got {len(destination)}")
    
    logger.info("Application finished.")


if __name__ == "__main__":
    main()
