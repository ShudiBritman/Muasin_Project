from kafka_consumer.kafka_consumer import ConsumerConn
from threading import Thread
from service.processor import Processor



def main():
    ConsumerConn.consumer_loop()
    return



if __name__ == "__main__":
    main()