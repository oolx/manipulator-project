import sys
import logging

log_format = '[%(asctime)s] %(levelname)s %(message)s'
datetime_format = '%Y-%m-%d %H:%M:%S'

logging.basicConfig(format=log_format,
                    datefmt=datetime_format,
                    level=logging.INFO)

log = logging.getLogger(__name__)
